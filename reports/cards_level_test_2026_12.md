# A season level for the yellow-cards model: test result (December 2026)

Rules: `data/audit/preregistration_cards_level_2026_12.md`, committed before this test ran. One run. [V] verified by `scripts/cards_level_test.py`.

**Result: fail.**

Pseudo-count chosen on 2021/22 and 2022/23: c = 400 yellow cards (change in mean log score per c: 50: -0.0006, 100: -0.0012, 200: -0.0017, 400: -0.0019, 800: -0.0018).

Change in the log score of the total yellow cards, adjusted minus unadjusted (below 0 is better), with 95% intervals.

| Where | Matches | Change (95% interval) |
|---|---|---|
| Test seasons 2023/24 to 2025/26, four leagues | 4,337 | -0.0016 (-0.0038 to +0.0006) |
| Premier League, test seasons | 1,140 | -0.0013 (-0.0080 to +0.0054) |
| La Liga, test seasons | 1,140 | +0.0011 (-0.0014 to +0.0036) |
| Ligue 1, test seasons | 917 | +0.0006 (-0.0019 to +0.0029) |
| Serie A, test seasons | 1,140 | -0.0063 (-0.0107 to -0.0020) |
| 2026/27 ledger, Premier League and La Liga | 189 | -0.0043 (-0.0126 to +0.0033) |

Pass rule:

1. Pooled test interval wholly below 0: no.
2. No league clearly worse on the test seasons: yes.
3. 2026/27 not clearly worse: yes.

## Reported, not part of the rule

| League and season | Matches | Actual yellows a game | Mean factor | Change in log score |
|---|---|---|---|---|
| Premier League 2021/22 | 380 | 3.40 | 1.055 | -0.0015 |
| Premier League 2022/23 | 380 | 3.59 | 1.039 | -0.0023 |
| Premier League 2023/24 | 380 | 4.17 | 1.092 | -0.0076 |
| Premier League 2024/25 | 380 | 4.05 | 1.039 | +0.0032 |
| Premier League 2025/26 | 380 | 3.75 | 0.960 | +0.0005 |
| La Liga 2021/22 | 380 | 5.14 | 1.041 | -0.0029 |
| La Liga 2022/23 | 380 | 5.02 | 1.033 | +0.0019 |
| La Liga 2023/24 | 380 | 4.77 | 1.002 | +0.0015 |
| La Liga 2024/25 | 380 | 4.48 | 0.987 | -0.0006 |
| La Liga 2025/26 | 380 | 4.41 | 0.975 | +0.0023 |
| Ligue 1 2021/22 | 380 | 3.94 | 1.022 | +0.0001 |
| Ligue 1 2022/23 | 380 | 3.39 | 0.970 | -0.0122 |
| Ligue 1 2023/24 | 306 | 3.89 | 1.018 | -0.0015 |
| Ligue 1 2024/25 | 306 | 3.75 | 1.019 | +0.0019 |
| Ligue 1 2025/26 | 305 | 3.75 | 1.008 | +0.0013 |
| Serie A 2021/22 | 380 | 4.71 | 1.026 | +0.0011 |
| Serie A 2022/23 | 380 | 4.51 | 0.992 | +0.0007 |
| Serie A 2023/24 | 380 | 4.32 | 0.989 | +0.0001 |
| Serie A 2024/25 | 380 | 3.82 | 0.938 | -0.0145 |
| Serie A 2025/26 | 380 | 3.70 | 0.968 | -0.0047 |

Over and under lines, change in log loss (below 0 is better):

| Line | Test seasons | 2026/27 | Happened / promised before / after, 2026/27 |
|---|---|---|---|
| over 3.5 | -0.0008 (-0.0026 to +0.0010) | -0.0052 (-0.0123 to +0.0017) | 67.7% / 58.2% / 60.4% |
| over 4.5 | -0.0013 (-0.0033 to +0.0007) | -0.0025 (-0.0100 to +0.0046) | 46.0% / 40.5% / 42.8% |
| over 5.5 | -0.0011 (-0.0029 to +0.0007) | -0.0035 (-0.0116 to +0.0034) | 32.8% / 25.7% / 27.7% |

Mean factor: test seasons 0.999, 2026/27 1.031 (189 matches to 2026-12-14).
The negative binomial copy scores -0.0000 against the stored distribution on the test seasons (the gap the comparison removes).

Correction: the pre-registration says the 2026/27 gap covers matches "to 16 Dec 2026". The last of those 189 matches with a result kicked off on 14 Dec 2026.

No live forecast changed. A pass is a proposal for Lang's decision only.
