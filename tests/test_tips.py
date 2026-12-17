import copy
import json
from datetime import date

import pandas as pd
import pytest

from fp.tips import picks as tp


def _match(mid, ph, pd_, pa, p25, tier_1x2, tier_25, kick="2026-11-22 15:00"):
    return {"match_id": mid, "league": "EPL", "kickoff_utc": kick, "home_id": "a",
            "away_id": "b", "p_home": ph, "p_draw": pd_, "p_away": pa, "p_over_2_5": p25,
            "tiers": json.dumps({"rule": "tiers_v1", "1x2": tier_1x2,
                                 "over_2_5": tier_25})}


@pytest.fixture
def cand():
    rows = [_match("m1", 0.70, 0.18, 0.12, 0.40, "High", "Low"),
            _match("m2", 0.20, 0.25, 0.55, 0.66, "Medium", "High"),
            _match("m3", 0.40, 0.30, 0.30, 0.52, "Low", "Low"),
            _match("m4", 0.80, 0.12, 0.08, 0.50, "High", "Low")]
    return tp.candidates(pd.DataFrame(rows))


def test_candidates_pick_likelier_side(cand):
    m1 = cand[cand.match_id == "m1"].set_index("market")
    assert m1.loc["1x2", "side"] == "home"
    assert m1.loc["over_2_5", "side"] == "under"
    assert m1.loc["over_2_5", "prob"] == pytest.approx(0.60)
    assert m1.loc["1x2", "fair_odds"] == pytest.approx(1.43)


def test_free_tips_one_per_match_and_skip_low(cand):
    free = tp.free_tips(cand)
    assert set(free.match_id) == {"m1", "m2", "m4"}   # m3 only has Low picks
    assert free.match_id.is_unique


def test_premium_high_only_sorted(cand):
    prem = tp.premium(cand)
    assert set(prem.tier) == {"High"}
    assert list(prem.match_id) == ["m4", "m1", "m2"]


def test_diamond_respects_min_odds(cand):
    d = tp.diamond(cand, tp.Settings(diamond_min_odds=1.30))
    assert list(d.match_id) == ["m1"]        # m4 at 0.80 has fair odds 1.25


def test_coupon_probability_is_product(cand):
    cps = {c["name"]: c for c in tp.coupons(cand)}
    assert cps["Double"]["prob"] == pytest.approx(0.80 * 0.70)
    assert cps["Treble"]["prob"] == pytest.approx(0.80 * 0.70 * 0.66)
    assert len({leg["match_id"] for leg in cps["Treble"]["legs"]}) == 3


def test_settle(cand):
    res = pd.DataFrame([{"match_id": "m1", "home_goals": 2, "away_goals": 0},
                        {"match_id": "m4", "home_goals": 1, "away_goals": 1}])
    st = tp.settle(cand[cand.market == "1x2"], res).set_index("match_id")["status"]
    assert st["m1"] == "won" and st["m4"] == "lost" and st["m2"] == "pending"
    st25 = tp.settle(cand[cand.market == "over_2_5"], res).set_index("match_id")["status"]
    assert st25["m1"] == "won"               # under 2.5, two goals


def test_coupon_settles_lost_if_any_leg_lost(cand):
    double = tp.coupons(cand)[0]
    res = pd.DataFrame([{"match_id": "m4", "home_goals": 0, "away_goals": 1},
                        {"match_id": "m1", "home_goals": 3, "away_goals": 0}])
    assert tp.settle_coupon(double, res) == "lost"


def test_basketball_candidates_and_settle():
    games = pd.DataFrame([
        {"game_id": "g1", "league": "ACB", "tip_utc": "2026-11-22 18:00",
         "home_name": "Real Madrid",
         "away_name": "Joventut", "p_home": 0.86},
        {"game_id": "g2", "league": "NBL", "tip_utc": "2026-11-22 06:00", "home_name": "Brisbane",
         "away_name": "Sydney", "p_home": 0.35},
        {"game_id": "g3", "league": "ACB", "tip_utc": "2026-11-22 18:00", "home_name": "A",
         "away_name": "B", "p_home": float("nan")}])
    c = tp.basketball_candidates(games, high=0.74, low=0.60).set_index("match_id")
    assert list(c.index) == ["g1", "g2"]                 # no chance, no pick
    assert c.loc["g1", "tier"] == "High" and c.loc["g1", "side"] == "home"
    assert c.loc["g2", "side"] == "away" and c.loc["g2", "prob"] == pytest.approx(0.65)
    assert c.loc["g2", "tier"] == "Medium"
    assert "Sydney to win" in c.loc["g2", "pick"]
    res = pd.DataFrame([{"match_id": "g1", "home_pts": 90, "away_pts": 95},
                        {"match_id": "g2", "home_pts": 70, "away_pts": 80}])
    st = tp.settle(c.reset_index(), res).set_index("match_id")["status"]
    assert st["g1"] == "lost" and st["g2"] == "won"


def test_basketball_and_football_mix_in_products(cand):
    games = pd.DataFrame([{"game_id": "g1", "league": "ACB", "tip_utc": "2026-11-22 18:00",
                           "home_name": "X", "away_name": "Y", "p_home": 0.90}])
    both = pd.concat([cand, tp.basketball_candidates(games, 0.74, 0.60)], ignore_index=True)
    prem = tp.premium(both)
    assert prem.iloc[0]["match_id"] == "g1"              # strongest High pick first
    assert prem.match_id.is_unique


def test_nbl_kept_out_of_diamond_and_coupons(cand):
    games = pd.DataFrame([{"game_id": "n1", "league": "NBL", "tip_utc": "2026-11-22 06:00",
                           "home_name": "X", "away_name": "Y", "p_home": 0.95}])
    both = pd.concat([cand, tp.basketball_candidates(games, 0.74, 0.60)], ignore_index=True)
    assert "n1" in set(tp.premium(both).match_id)          # Premium keeps it
    assert "n1" not in set(tp.diamond(both).match_id)
    assert all(leg["match_id"] != "n1" for c in tp.coupons(both) for leg in c["legs"])


def test_top3_bankers_full_card(cand):
    t3 = tp.top3(cand)
    assert list(t3.match_id) == ["m4", "m1", "m2"]        # likeliest first, Medium or better
    assert set(tp.bankers(cand).tier) == {"High"}
    assert len(tp.bankers(cand)) == 3                      # no cap: every High game
    fc = tp.full_card(cand)
    assert fc.groupby("match_id").size().max() <= 2
    # m1 has result (High) and goals (Low): only Medium or better, so one pick
    assert (fc.match_id == "m1").sum() == 1


def test_full_card_two_families_not_two_goal_lines():
    rows = [{"match_id": "x", "league": "EPL", "kickoff_utc": "2026-11-22 15:00",
             "home_id": "a", "away_id": "b", "p_home": 0.70, "p_draw": 0.2, "p_away": 0.1,
             "p_over_1_5": 0.85, "p_over_2_5": 0.70,
             "tiers": json.dumps({"rule": "tiers_v1", "1x2": "High", "over_1_5": "High",
                                  "over_2_5": "High"})}]
    fc = tp.full_card(tp.candidates(pd.DataFrame(rows)))
    assert sorted(fc.market) == ["1x2", "over_1_5"]       # one goals pick, one result pick


def test_correct_scores_and_settle():
    fc = pd.DataFrame([
        {"match_id": "a", "league": "EPL", "kickoff_utc": "t", "home_id": "h", "away_id": "w",
         "top_scorelines": json.dumps([{"score": "1-1", "p": 0.11}, {"score": "2-1", "p": 0.12}])},
        {"match_id": "b", "league": "EPL", "kickoff_utc": "t", "home_id": "h", "away_id": "w",
         "top_scorelines": json.dumps([{"score": "0-0", "p": 0.14}])},
        {"match_id": "c", "league": "EPL", "kickoff_utc": "t", "home_id": "h", "away_id": "w",
         "top_scorelines": None}])
    cs = tp.correct_scores(fc, n=5)
    assert list(cs.match_id) == ["b", "a"] and list(cs.side) == ["0-0", "2-1"]
    res = pd.DataFrame([{"match_id": "a", "home_goals": 2, "away_goals": 1},
                        {"match_id": "b", "home_goals": 1, "away_goals": 0}])
    st = tp.settle(cs, res).set_index("match_id")["status"]
    assert st["a"] == "won" and st["b"] == "lost"


def test_accumulators_named_by_size(cand):
    acc = tp.accumulators(cand, sizes=(3,))
    assert [a["name"] for a in acc] == ["3-fold"]
    assert acc[0]["prob"] == pytest.approx(0.80 * 0.70 * 0.66)


def test_bb_markets_match_live():
    import importlib.util
    import sys
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location("make_tips", root / "scripts" / "make_tips.py")
    mt = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(root / "basketball"))
    spec.loader.exec_module(mt)
    live = importlib.import_module("live")
    assert {k: tuple(v) for k, v in live.MARKETS.items()} == mt.BB_MARKETS


def _make_tips():
    import importlib.util
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location("make_tips", root / "scripts" / "make_tips.py")
    mt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mt)
    return mt


def test_scorecard_counts_and_scores(cand):
    mt = _make_tips()
    res = pd.DataFrame([{"match_id": "m4", "home_goals": 2, "away_goals": 0},
                        {"match_id": "m1", "home_goals": 0, "away_goals": 1},
                        {"match_id": "g9", "home_pts": 80, "away_pts": 75}])
    scores = mt.score_text(res)
    assert scores == {"m4": "2-0", "m1": "0-1", "g9": "80-75"}
    sc = mt.scorecard(cand, pd.DataFrame(columns=["match_id", "league", "kickoff_utc", "home_id",
                                                   "away_id", "top_scorelines"]),
                      res, {}, scores)
    b = sc["categories"]["bankers"]
    assert (b["won"], b["lost"], b["pending"]) == (1, 1, 1)     # m4 won, m1 lost, m2 waiting
    assert b["expected"] == pytest.approx(0.80 + 0.70)          # settled picks only
    assert {p["match_id"]: p["score"] for p in b["picks"]}["m4"] == "2-0"


# Tip history (data/tips/tips_history.json): one frozen entry per finished Juba day.
NOW = pd.Timestamp("2026-12-17T06:46:00Z")
NO_RESULTS = pd.DataFrame(columns=["match_id", "home_goals", "away_goals"])


def _hist_inputs(c, kicks=None):
    """Candidates with a Juba `day` column, plus an empty correct-score frame."""
    c = c.copy()
    if kicks:
        c["kickoff_utc"] = c["match_id"].map(kicks).fillna(c["kickoff_utc"])
    c["kickoff_utc"] = pd.to_datetime(c["kickoff_utc"], utc=True)
    c["day"] = c["kickoff_utc"].dt.tz_convert("Africa/Juba").dt.date
    pk = pd.DataFrame(columns=["match_id", "league", "kickoff_utc", "home_id", "away_id",
                               "top_scorelines", "day"])
    return c, pk


def test_history_writes_only_finished_juba_days(cand):
    mt = _make_tips()
    # 21:30 UTC is 23:30 in Juba (16 Dec); 22:30 UTC is 00:30 in Juba (17 Dec, today)
    c, pk = _hist_inputs(cand, {"m1": "2026-12-16 21:30", "m4": "2026-12-16 21:30",
                                "m2": "2026-12-16 22:30", "m3": "2026-12-16 22:30"})
    h = mt.update_history(None, c, pk, NO_RESULTS, {}, date(2026, 12, 17), NOW)
    assert list(h["days"]) == ["2026-12-16"]
    assert h["first_day"] == h["last_day"] == "2026-12-16"
    assert {p["match_id"] for p in h["days"]["2026-12-16"]["bankers"]} == {"m1", "m4"}


def test_history_replayed_flag(cand):
    mt = _make_tips()
    late = cand.assign(match_id=cand["match_id"] + "b", kickoff_utc="2026-11-22 15:00")
    c, pk = _hist_inputs(pd.concat([cand.assign(kickoff_utc="2026-11-21 15:00"), late],
                                   ignore_index=True))
    h = mt.update_history(None, c, pk, NO_RESULTS, {}, date(2026, 11, 25), NOW)
    assert h["days"]["2026-11-21"]["replayed"] is True
    assert h["days"]["2026-11-22"]["replayed"] is False
    assert h["days"]["2026-11-22"]["rule"] == "tips_v3"
    assert h["live_rules_from"] == "2026-11-22"


def test_history_freezes_stored_days(cand, monkeypatch):
    mt = _make_tips()
    c, pk = _hist_inputs(cand)
    h1 = mt.update_history(None, c, pk, NO_RESULTS, {}, date(2026, 11, 25), NOW)
    monkeypatch.setattr(mt, "day_categories",
                        lambda c, p: {k: c.iloc[0:0] for k in mt.CATEGORIES})
    h2 = mt.update_history(copy.deepcopy(h1), c, pk, NO_RESULTS, {}, date(2026, 11, 25), NOW)
    assert h2["days"] == h1["days"]
    assert h1["days"]["2026-11-22"]["bankers"]                   # not empty to begin with


def test_history_fills_pending_only(cand):
    mt = _make_tips()
    c, pk = _hist_inputs(cand)
    today = date(2026, 11, 25)
    h1 = mt.update_history(None, c, pk, NO_RESULTS, {}, today, NOW)
    assert {p["status"] for p in h1["days"]["2026-11-22"]["bankers"]} == {"pending"}
    res = pd.DataFrame([{"match_id": "m4", "home_goals": 2, "away_goals": 0},
                        {"match_id": "m1", "home_goals": 0, "away_goals": 1}])
    h2 = mt.update_history(copy.deepcopy(h1), c, pk, res, mt.score_text(res), today, NOW)
    b = {p["match_id"]: p for p in h2["days"]["2026-11-22"]["bankers"]}
    assert (b["m4"]["status"], b["m4"]["score"]) == ("won", "2-0")
    assert (b["m1"]["status"], b["m1"]["score"]) == ("lost", "0-1")
    res2 = pd.DataFrame([{"match_id": "m4", "home_goals": 2, "away_goals": 0},
                         {"match_id": "m1", "home_goals": 3, "away_goals": 0}])
    h3 = mt.update_history(copy.deepcopy(h2), c, pk, res2, mt.score_text(res2), today, NOW)
    b3 = {p["match_id"]: p for p in h3["days"]["2026-11-22"]["bankers"]}
    assert (b3["m1"]["status"], b3["m1"]["score"]) == ("lost", "0-1")   # settled stays put


def test_history_no_result_stays_pending(cand):
    mt = _make_tips()
    games = pd.DataFrame([{"game_id": "g9", "league": "ACB", "tip_utc": "2026-11-22 18:00",
                           "home_name": "X", "away_name": "Y", "p_home": 0.90}])
    both = pd.concat([cand, tp.basketball_candidates(games, 0.74, 0.60)], ignore_index=True)
    c, pk = _hist_inputs(both)
    res = pd.DataFrame([{"match_id": "m4", "home_goals": 2, "away_goals": 0},
                        {"match_id": "g9", "home_pts": 80, "away_pts": 80}])
    h = mt.update_history(None, c, pk, res, mt.score_text(res), date(2026, 11, 25), NOW)
    day = h["days"]["2026-11-22"]
    picks = {p["match_id"]: p for k in mt.CATEGORIES for p in day[k]}
    assert (picks["m2"]["status"], picks["m2"]["score"]) == ("pending", None)  # no result row
    assert picks["g9"]["status"] == "pending"                                  # a tie
    assert picks["m4"]["status"] == "won"


def test_history_pick_fields(cand):
    mt = _make_tips()
    c, pk = _hist_inputs(cand)
    h = mt.update_history(None, c, pk, NO_RESULTS, {}, date(2026, 11, 25), NOW)
    pick = h["days"]["2026-11-22"]["bankers"][0]
    assert set(pick) == {"match_id", "league", "kickoff_utc", "home", "away", "market", "side",
                         "pick", "prob", "fair_odds", "tier", "status", "score"}
    assert pick["kickoff_utc"] == "2026-11-22T15:00:00Z"


def test_record_from_history(cand):
    mt = _make_tips()
    c, pk = _hist_inputs(cand)
    res = pd.DataFrame([{"match_id": "m4", "home_goals": 2, "away_goals": 0},
                        {"match_id": "m1", "home_goals": 0, "away_goals": 1}])
    h = mt.update_history(None, c, pk, res, mt.score_text(res), date(2026, 11, 25), NOW)
    rec = mt.record_from_history(h)
    assert rec["bankers"] == {"won": 1, "lost": 1, "pending": 1}
    assert set(rec) >= set(mt.CATEGORIES)


def test_write_history_one_day_per_line(cand, tmp_path):
    mt = _make_tips()
    late = cand.assign(match_id=cand["match_id"] + "b", kickoff_utc="2026-11-23 15:00")
    c, pk = _hist_inputs(pd.concat([cand, late], ignore_index=True))
    h = mt.update_history(None, c, pk, NO_RESULTS, {}, date(2026, 11, 25), NOW)
    mt.write_history(h, tmp_path / "h.json")
    text = (tmp_path / "h.json").read_text()
    assert json.loads(text) == h
    assert sum(line.startswith('"2026-') for line in text.splitlines()) == len(h["days"]) == 2


def test_history_moved_kickoff_stays_pending(cand):
    """A postponed match keeps its id; its old day's pick must not settle from the replay."""
    mt = _make_tips()
    c, pk = _hist_inputs(cand)
    h1 = mt.update_history(None, c, pk, NO_RESULTS, {}, date(2026, 11, 25), NOW)
    assert "m4" in {p["match_id"] for p in h1["days"]["2026-11-22"]["bankers"]}
    c2, pk2 = _hist_inputs(cand, {"m4": "2026-12-09 15:00"})          # moved 17 days later
    res = pd.DataFrame([{"match_id": "m4", "home_goals": 2, "away_goals": 0}])
    h2 = mt.update_history(copy.deepcopy(h1), c2, pk2, res, mt.score_text(res),
                           date(2026, 12, 17), NOW)
    old = {p["match_id"]: p for p in h2["days"]["2026-11-22"]["bankers"]}["m4"]
    assert (old["status"], old["score"]) == ("pending", None)
    new = {p["match_id"]: p for p in h2["days"]["2026-12-09"]["bankers"]}["m4"]
    assert new["status"] == "won"
    assert mt.record_from_history(h2)["bankers"]["won"] == 1         # counted once


def test_read_history_bad_file(tmp_path, capsys):
    mt = _make_tips()
    p = tmp_path / "h.json"
    assert mt.read_history(p) == (None, True)                        # no file yet: fine
    p.write_text('{"v":1,"days":{"2026-11-22"', encoding="utf-8")    # cut off mid-write
    assert mt.read_history(p) == (None, False)
    p.write_text('{"v":1}', encoding="utf-8")                        # no days
    assert mt.read_history(p) == (None, False)
    p.write_text('{"v":1,"days":{}}', encoding="utf-8")
    assert mt.read_history(p) == ({"v": 1, "days": {}}, True)
    assert "unreadable" in capsys.readouterr().out


def _yellows(mid, p55, kick):
    return {"match_id": mid, "league": "EPL", "kickoff_utc": kick, "home_id": "a", "away_id": "b",
            "p_home": 0.4, "p_draw": 0.3, "p_away": 0.3, "p_yellows_over_5_5": p55,
            "tiers": json.dumps({"rule": "tiers_v1", "1x2": "Low", "yellows_over_5_5": "Medium"})}


def test_under_5_5_yellows_paused_from_19_dec():
    # Lang, 17 Dec 2026 ("A and B together"): Under 5.5 yellow cards out of the tips for games
    # from 19 Dec (Juba) until the cards test decides; earlier days keep their picks.
    rows = [_yellows("before", 0.20, "2026-12-18 19:00"),     # 21:00 Juba on 18 Dec
            _yellows("late18", 0.20, "2026-12-18 21:30"),     # 23:30 Juba on 18 Dec
            _yellows("after", 0.20, "2026-12-18 22:30"),      # 00:30 Juba on 19 Dec
            _yellows("over", 0.70, "2026-12-20 15:00")]       # the Over side stays
    c = tp.candidates(pd.DataFrame(rows))
    y = c[c["market"] == "yellows_over_5_5"].set_index("match_id")
    assert set(y.index) == {"before", "late18", "over"}
    assert y.loc["before", "side"] == "under" and y.loc["over", "side"] == "over"
    assert set(c[c["market"] == "1x2"]["match_id"]) == {"before", "late18", "after", "over"}


def test_history_rule_label_after_pause(cand):
    mt = _make_tips()
    c, pk = _hist_inputs(cand, {"m1": "2026-12-18 15:00", "m4": "2026-12-18 15:00",
                                "m2": "2026-12-19 15:00", "m3": "2026-12-19 15:00"})
    h = mt.update_history(None, c, pk, NO_RESULTS, {}, date(2026, 12, 20), NOW)
    assert h["days"]["2026-12-18"]["rule"] == "tips_v3"
    assert h["days"]["2026-12-19"]["rule"] == "tips_v3.1"
    assert "Under 5.5 yellow cards" in h["rules"]["tips_v3.1"]
    assert set(h["rules"]) == {"tips_v3", "tips_v3.1"}
