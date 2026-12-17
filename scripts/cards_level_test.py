"""Test of one accuracy candidate: a season level for the yellow-cards model.

Rules are fixed in data/audit/preregistration_cards_level_2026_12.md, written and committed
before this script was run on the stored forecasts. Run once:

    uv run python scripts/cards_level_test.py

Each forecast's expected yellow cards is scaled by (A + c) / (F + c): A is the yellows in the
same league and season's matches played before the lock date, F the model's expected yellows
for those matches. c is chosen on 2021/22 and 2022/23 only. Nothing here changes a live
forecast.
"""

from __future__ import annotations

import json
import sys

import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import nbinom, poisson

from fp import ROOT
from fp.evaluate import metrics

REPORT = ROOT / "reports" / "cards_level_test_2026_12.md"
RESULTS = ROOT / "data" / "audit" / "cards_level_test_2026_12.json"
TOP = 16                          # last bin holds 16 or more yellow cards
GRID = (50.0, 100.0, 200.0, 400.0, 800.0)
TUNE, TEST, LIVE = (2021, 2022), (2023, 2024, 2025), 2026
LINES = (3.5, 4.5, 5.5)
NAMES = {"EPL": "Premier League", "LaLiga": "La Liga", "SerieA": "Serie A",
         "Ligue1": "Ligue 1"}


def nb_pmf(mean: float, alpha: float | None) -> np.ndarray:
    """Chances of 0 to 16 yellow cards (16 holds 16 or more) from a negative binomial with
    this mean and dispersion alpha; Poisson when alpha is None."""
    k = np.arange(TOP)
    if alpha is None:
        head, tail = poisson.pmf(k, mean), poisson.sf(TOP - 1, mean)
    else:
        q = alpha / (alpha + mean)
        head, tail = nbinom.pmf(k, alpha, q), nbinom.sf(TOP - 1, alpha, q)
    return np.append(head, tail)


def alpha_from_pmf(pmf: np.ndarray) -> float | None:
    """Dispersion of the negative binomial with the same mean and variance; None if the
    variance is not above the mean (then the Poisson is used)."""
    k = np.arange(len(pmf))
    m = float(np.dot(k, pmf))
    v = float(np.dot(k ** 2, pmf)) - m * m
    return m * m / (v - m) if v > m else None


def alpha_from_lines(mean: float, p35: float, p45: float, p55: float) -> float:
    """Dispersion that best fits the chances of over 3.5, 4.5 and 5.5 (least squares)."""
    want = np.array([p35, p45, p55])

    def err(log_a: float) -> float:
        p = nb_pmf(mean, float(np.exp(log_a)))
        return float(np.sum((np.array([p[4:].sum(), p[5:].sum(), p[6:].sum()]) - want) ** 2))

    return float(np.exp(minimize_scalar(err, bounds=(np.log(0.5), np.log(1000.0)),
                                        method="bounded").x))


def factors(rows: pd.DataFrame, c: float) -> np.ndarray:
    """(A + c) / (F + c) per row. A and F sum the yellows and the expected yellows of the
    same league and season's matches with a result, played before the row's lock date."""
    out = np.ones(len(rows))
    pos = np.arange(len(rows))
    for _, g in rows.assign(_pos=pos).groupby(["league", "season"]):
        done = g[g["y"].notna()]
        by_day = done.groupby("match_date")[["y", "exp"]].sum().sort_index()
        days = by_day.index.to_numpy()
        cum_y = np.concatenate([[0.0], np.cumsum(by_day["y"].to_numpy(float))])
        cum_f = np.concatenate([[0.0], np.cumsum(by_day["exp"].to_numpy(float))])
        i = np.searchsorted(days, g["lock_date"].to_numpy(), side="left")
        out[g["_pos"].to_numpy()] = (cum_y[i] + c) / (cum_f[i] + c)
    return out


def log_score(pmf: np.ndarray, y: np.ndarray) -> np.ndarray:
    y = np.minimum(np.asarray(y, int), TOP)
    return -np.log(np.clip(pmf[np.arange(len(y)), y], 1e-12, None))


def paired(diff: np.ndarray, seed: int = 0, n_boot: int = 2000) -> dict:
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(diff), size=(n_boot, len(diff)))
    lo, hi = np.quantile(diff[idx].mean(axis=1), [0.025, 0.975])
    return {"mean": float(diff.mean()), "lo": float(lo), "hi": float(hi), "n": int(len(diff))}


def _dates(s: pd.Series) -> np.ndarray:
    return pd.to_datetime(s, utc=True).dt.tz_localize(None).dt.normalize().to_numpy()


def stored() -> pd.DataFrame:
    """Stored walk-forward forecasts, 2021/22 to 2025/26, four leagues, with results."""
    parts = []
    for bt, res in (("data/backtests", "data/processed"),
                    ("data/backtests/trial", "data/processed/trial")):
        f = pd.read_parquet(ROOT / bt / "cards_nb_walkforward_2021_2025.parquet")
        m = pd.read_parquet(ROOT / res / "matches.parquet").set_index("match_id")
        f = f[f["match_id"].isin(m.index)]
        mm = m.loc[f["match_id"]]
        parts.append(pd.DataFrame({
            "match_id": f["match_id"].to_numpy(), "league": f["league"].to_numpy(),
            "season": f["season"].to_numpy(int), "exp": f["exp_total"].to_numpy(float),
            "pmf": list(np.vstack(f["pmf"].to_numpy())),
            "match_date": _dates(mm["kickoff_utc"]), "lock_date": _dates(f["lock_utc"]),
            "y": (mm["home_yellows"] + mm["away_yellows"]).to_numpy(float)}))
    d = pd.concat(parts, ignore_index=True)
    d["alpha"] = [alpha_from_pmf(p) for p in d["pmf"]]
    return d


def ledger() -> pd.DataFrame:
    """2026/27: the locked cards forecasts (last lock per match) and results."""
    p = pd.read_parquet(ROOT / "ledger" / "predictions.parquet")
    p = p[p["exp_yellows"].notna()].sort_values("lock_utc").drop_duplicates("match_id",
                                                                            keep="last")
    r = pd.read_parquet(ROOT / "ledger" / "results.parquet")
    d = p.merge(r[["match_id", "home_yellows", "away_yellows"]], on="match_id", how="left")
    d = d[d["league"].isin(["EPL", "LaLiga"])]
    out = pd.DataFrame({
        "match_id": d["match_id"].to_numpy(), "league": d["league"].to_numpy(),
        "season": LIVE, "exp": d["exp_yellows"].to_numpy(float),
        "match_date": _dates(d["kickoff_utc"]), "lock_date": _dates(d["lock_utc"]),
        "y": (d["home_yellows"] + d["away_yellows"]).to_numpy(float),
        "p35": d["p_yellows_over_3_5"].to_numpy(float),
        "p45": d["p_yellows_over_4_5"].to_numpy(float),
        "p55": d["p_yellows_over_5_5"].to_numpy(float)})
    out["alpha"] = [alpha_from_lines(m, a, b, c) for m, a, b, c in
                    zip(out["exp"], out["p35"], out["p45"], out["p55"], strict=True)]
    return out


def pmfs(d: pd.DataFrame, f: np.ndarray) -> np.ndarray:
    return np.vstack([nb_pmf(m * k, a) for m, k, a in
                      zip(d["exp"], f, d["alpha"], strict=True)])


def change(d: pd.DataFrame, c: float) -> pd.DataFrame:
    """Per match (with a result): the factor, the log scores and the line chances."""
    f = factors(d, c)
    keep = d["y"].notna().to_numpy()
    d, f = d[keep].reset_index(drop=True), f[keep]
    y = d["y"].to_numpy(int)
    base, new = pmfs(d, np.ones(len(d))), pmfs(d, f)
    out = d[["match_id", "league", "season"]].assign(
        factor=f, y=y, ls_base=log_score(base, y), ls_new=log_score(new, y))
    out["diff"] = out["ls_new"] - out["ls_base"]
    for line in LINES:
        k = int(line + 0.5)
        out[f"base_{line}"], out[f"new_{line}"] = base[:, k:].sum(1), new[:, k:].sum(1)
    if "pmf" in d:
        out["ls_stored"] = log_score(np.vstack(d["pmf"].to_numpy()), y)
    return out


def lines_report(g: pd.DataFrame) -> dict:
    out = {}
    for line in LINES:
        hit = (g["y"] > line).to_numpy(bool)
        diff = (metrics.binary_log_loss(g[f"new_{line}"].to_numpy(), hit)
                - metrics.binary_log_loss(g[f"base_{line}"].to_numpy(), hit))
        out[str(line)] = {**paired(diff), "rate": float(hit.mean()),
                          "promised_base": float(g[f"base_{line}"].mean()),
                          "promised_new": float(g[f"new_{line}"].mean())}
    return out


def main() -> int:
    hist, live = stored(), ledger()
    tuning = {}
    for c in GRID:
        t = change(hist[hist["season"].isin(TUNE)], c)
        tuning[str(c)] = float(t["ls_new"].mean() - t["ls_base"].mean())
    c = float(min(GRID, key=lambda v: tuning[str(v)]))
    h = change(hist, c)
    test = h[h["season"].isin(TEST)]
    lv = change(live, c)
    pooled = paired(test["diff"].to_numpy())
    leagues = {lg: paired(g["diff"].to_numpy()) for lg, g in test.groupby("league")}
    by_season = {f"{lg} {s}": {"mean": float(g["diff"].mean()), "n": len(g),
                               "factor": float(g["factor"].mean()),
                               "actual": float(g["y"].mean())}
                 for (lg, s), g in h.groupby(["league", "season"])}
    live_res = paired(lv["diff"].to_numpy())
    rule = {"pooled_below_0": pooled["hi"] < 0,
            "no_league_clearly_worse": all(v["lo"] <= 0 for v in leagues.values()),
            "live_not_clearly_worse": live_res["lo"] <= 0}
    res = {"c": c, "tuning": tuning, "pooled_test": pooled, "leagues_test": leagues,
           "by_league_season": by_season, "live_2026": live_res, "rule": rule,
           "pass": all(rule.values()),
           "copy_gap_test": float(test["ls_base"].mean() - test["ls_stored"].mean()),
           "lines_test": lines_report(test), "lines_live": lines_report(lv),
           "mean_factor_test": float(test["factor"].mean()),
           "mean_factor_live": float(lv["factor"].mean()),
           "live_matches": int(len(lv)), "live_last_kickoff": str(live["match_date"].max())}
    RESULTS.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    write(res)
    return 0


def _ci(r: dict) -> str:
    return f"{r['mean']:+.4f} ({r['lo']:+.4f} to {r['hi']:+.4f})"


def write(r: dict) -> None:
    yes = {True: "yes", False: "no"}
    lines = [
        "# A season level for the yellow-cards model: test result (December 2026)", "",
        "Rules: `data/audit/preregistration_cards_level_2026_12.md`, committed before this "
        "test ran. One run. [V] verified by `scripts/cards_level_test.py`.", "",
        f"**Result: {'pass' if r['pass'] else 'fail'}.**", "",
        f"Pseudo-count chosen on 2021/22 and 2022/23: c = {r['c']:.0f} yellow cards "
        "(change in mean log score per c: "
        + ", ".join(f"{float(k):.0f}: {v:+.4f}" for k, v in r["tuning"].items()) + ").", "",
        "Change in the log score of the total yellow cards, adjusted minus unadjusted "
        "(below 0 is better), with 95% intervals.", "",
        "| Where | Matches | Change (95% interval) |", "|---|---|---|",
        f"| Test seasons 2023/24 to 2025/26, four leagues | {r['pooled_test']['n']:,} | "
        f"{_ci(r['pooled_test'])} |"]
    for lg, v in r["leagues_test"].items():
        lines.append(f"| {NAMES.get(lg, lg)}, test seasons | {v['n']:,} | {_ci(v)} |")
    lv = r["live_2026"]
    lines += [f"| 2026/27 ledger, Premier League and La Liga | {lv['n']:,} | {_ci(lv)} |", "",
              "Pass rule:", "",
              f"1. Pooled test interval wholly below 0: {yes[r['rule']['pooled_below_0']]}.",
              "2. No league clearly worse on the test seasons: "
              f"{yes[r['rule']['no_league_clearly_worse']]}.",
              f"3. 2026/27 not clearly worse: {yes[r['rule']['live_not_clearly_worse']]}.", "",
              "## Reported, not part of the rule", "",
              "| League and season | Matches | Actual yellows a game | Mean factor | "
              "Change in log score |", "|---|---|---|---|---|"]
    for k, v in r["by_league_season"].items():
        lg, s = k.split()
        lines.append(f"| {NAMES.get(lg, lg)} {s}/{int(s) % 100 + 1:02d} | {v['n']} | "
                     f"{v['actual']:.2f} | {v['factor']:.3f} | {v['mean']:+.4f} |")
    lines += ["", "Over and under lines, change in log loss (below 0 is better):", "",
              "| Line | Test seasons | 2026/27 | Happened / promised before / after, "
              "2026/27 |", "|---|---|---|---|"]
    for line in LINES:
        t, v = r["lines_test"][str(line)], r["lines_live"][str(line)]
        lines.append(f"| over {line} | {_ci(t)} | {_ci(v)} | {v['rate']:.1%} / "
                     f"{v['promised_base']:.1%} / {v['promised_new']:.1%} |")
    lines += ["", f"Mean factor: test seasons {r['mean_factor_test']:.3f}, 2026/27 "
              f"{r['mean_factor_live']:.3f} ({r['live_matches']} matches to "
              f"{r['live_last_kickoff'][:10]}).",
              f"The negative binomial copy scores {r['copy_gap_test']:+.4f} against the "
              "stored distribution on the test seasons (the gap the comparison removes).", "",
              "No live forecast changed. A pass is a proposal for Lang's decision only.", ""]
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    np.seterr(all="ignore")
    sys.exit(main())
