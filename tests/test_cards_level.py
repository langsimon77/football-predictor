import sys

import numpy as np
import pandas as pd
import pytest
from scipy.stats import nbinom

from fp import ROOT

sys.path.insert(0, str(ROOT / "scripts"))
import cards_level_test as cl  # noqa: E402


def test_nb_pmf_folds_tail_and_keeps_mean():
    p = cl.nb_pmf(4.2, 8.0)
    assert p.shape == (17,)
    assert p.sum() == pytest.approx(1.0)
    n, q = 8.0, 8.0 / (8.0 + 4.2)
    assert p[3] == pytest.approx(nbinom.pmf(3, n, q))
    assert p[16] == pytest.approx(nbinom.sf(15, n, q))
    assert np.dot(np.arange(17), p) == pytest.approx(4.2, abs=0.01)


def test_nb_pmf_without_alpha_is_poisson():
    p = cl.nb_pmf(4.0, None)
    assert p[0] == pytest.approx(np.exp(-4.0))


def test_alpha_from_pmf_recovers_alpha():
    assert cl.alpha_from_pmf(cl.nb_pmf(4.2, 8.0)) == pytest.approx(8.0, rel=0.02)
    assert cl.alpha_from_pmf(cl.nb_pmf(4.2, None)) is None


def test_alpha_from_lines_recovers_alpha():
    p = cl.nb_pmf(4.5, 6.0)
    lines = [p[4:].sum(), p[5:].sum(), p[6:].sum()]
    assert cl.alpha_from_lines(4.5, *lines) == pytest.approx(6.0, rel=0.05)


def test_factor_uses_only_earlier_days_of_same_league_and_season():
    rows = pd.DataFrame({
        "league": ["L1", "L1", "L1", "L2", "L1"],
        "season": [1, 1, 1, 1, 2],
        "match_date": pd.to_datetime(["2026-01-01", "2026-01-01", "2026-01-02",
                                      "2026-01-02", "2026-01-02"]),
        "lock_date": pd.to_datetime(["2026-01-01", "2026-01-01", "2026-01-02",
                                     "2026-01-02", "2026-01-02"]),
        "exp": [4.0, 4.0, 4.0, 4.0, 4.0],
        "y": [6, 4, 0, 9, 9]})
    f = cl.factors(rows, c=10.0)
    assert f[0] == f[1] == 1.0                       # season start: nothing played yet
    assert f[2] == pytest.approx((10 + 10) / (8 + 10))  # both 1 Jan games, not its own
    assert f[3] == 1.0 and f[4] == 1.0                # other league, other season


def test_factor_skips_rows_without_result():
    rows = pd.DataFrame({
        "league": ["L1", "L1"], "season": [1, 1],
        "match_date": pd.to_datetime(["2026-01-01", "2026-01-02"]),
        "lock_date": pd.to_datetime(["2026-01-01", "2026-01-02"]),
        "exp": [4.0, 4.0], "y": [np.nan, 3.0]})
    assert cl.factors(rows, c=10.0)[1] == 1.0


def test_log_score_caps_at_16():
    pmf = np.tile(cl.nb_pmf(4.0, 5.0), (2, 1))
    s = cl.log_score(pmf, np.array([3, 20]))
    assert s[0] == pytest.approx(-np.log(pmf[0, 3]))
    assert s[1] == pytest.approx(-np.log(pmf[1, 16]))
