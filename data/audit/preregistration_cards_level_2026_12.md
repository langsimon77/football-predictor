# Pre-registration: a season level for the yellow-cards model (17 December 2026)

Written and committed before the test is run. The test runs once.

## Why

In the 2026/27 ledger the cards model forecast too few yellow cards. Over 189 EPL and La
Liga matches to 16 Dec 2026, matches averaged 4.56 yellows against a forecast of 4.20
(standard error 0.14). By month the gap was +0.38 (October), +0.63 (November) and -0.02
(December). The tips felt it: Under 5.5 yellow cards won 26 of 42 against 32.3 expected.

The model (`cards_nb_v1`) learns its overall level from about three seasons of matches,
weighted toward recent ones (decay 0.002 a day, window 1,100 days). A change in how
often referees book players this season therefore reaches the forecast slowly.

## An honest limit [V]

The idea came from looking at 2026/27. So 2026/27 cannot decide the test on its own: it
may only stop a pass, never make one. The pass is decided on the stored seasons
2023/24 to 2025/26. I have not looked at those seasons' card results by league and season
before writing this.

## Hypothesis

Scaling each forecast's expected yellow cards by a league-season factor, learned from the
same season's matches already played, improves the forecast of the total yellow cards.

## The factor

For a match in league L and season S, locked at time T:

- A = the total yellow cards in the matches of L and S played before T's date.
- F = the sum of the model's expected yellows for those same matches, as published at
  their own lock.
- factor = (A + c) / (F + c), where c is a pseudo-count of yellow cards that pulls the
  factor toward 1 when few matches have been played. At the start of a season the
  factor is 1.

Only matches with both a stored forecast and a result count in A and F. No result from
the match's own date or later is used.

## Turning the factor into a forecast

Each stored forecast is a distribution of the total yellows from 0 to 16 (16 holds 16 or
more). From its mean m and variance v, take the negative binomial with the same mean and
dispersion: alpha = m² / (v − m). The adjusted forecast is that negative binomial with mean
factor × m and the same alpha, with 16 or more folded into the last bin. If v ≤ m, use the
Poisson with that mean instead.

The comparison is the adjusted forecast against the same negative binomial with factor 1.
That isolates the factor from the small difference between the stored distribution and
its negative binomial copy. That difference is reported as well.

## Choosing c (before the test seasons)

Grid: c = 50, 100, 200, 400, 800 yellow cards (about 11 to 180 matches' worth). Pick the c
with the lowest mean log score on the tuning seasons 2021/22 and 2022/23, pooled over the
four leagues. One c for every league. Nothing else is tuned.

## Data

- Stored walk-forward forecasts of `cards_nb_v1`, EPL and La Liga
  (`data/backtests/cards_nb_walkforward_2021_2025.parquet`) and Serie A and Ligue 1
  (`data/backtests/trial/cards_nb_walkforward_2021_2025.parquet`), 2021/22 to 2025/26.
- Results: `data/processed/matches.parquet` and `data/processed/trial/matches.parquet`.
- 2026/27: the locked ledger (`ledger/predictions.parquet`, the rows carrying the cards
  forecast, and `ledger/results.parquet`), EPL and La Liga, every match with a result on
  the day the test runs. The ledger starts on 9 Oct 2026, so the factor for 2026/27 uses
  ledger matches only. The ledger keeps only the expected yellows and the chances of over
  3.5, 4.5 and 5.5, so there alpha is the value that best fits those three chances
  (least squares).

No new data.

## Metric

Log score of the total yellow cards: minus the log of the chance the forecast gave the
actual total (16 or more counts as 16). Lower is better. The change is adjusted minus
factor 1, so below 0 is better. Paired bootstrap 95% interval over matches, 2,000
resamples, seed 0.

## Pass rule

The factor passes when all three hold:

1. Test seasons 2023/24 to 2025/26, pooled over the four leagues: the whole interval of
   the change is below 0.
2. No league is clearly worse on the test seasons: no league's interval lies wholly
   above 0.
3. 2026/27 (EPL and La Liga ledger): the interval does not lie wholly above 0.

Reported, not part of the rule: the change per league and season, the log loss of over
3.5, 4.5 and 5.5 yellow cards, the mean factor, and calibration of over 5.5.

## What happens next

- Fail: nothing changes. The Under 5.5 yellow cards pause in the tips stays until Lang
  decides otherwise. The result is recorded.
- Pass: a proposal goes into `docs/MODEL_CHANGELOG.md` for Lang's decision. No live
  forecast changes without Lang's yes.

Script: `scripts/cards_level_test.py`. Result files: `reports/cards_level_test_2026_12.md`,
`data/audit/cards_level_test_2026_12.json`.
