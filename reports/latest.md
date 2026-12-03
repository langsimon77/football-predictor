# Latest predictions

Updated Thu 03 Dec 2026, 10:11 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Thu 03 Dec 22:00 | Tottenham v Fulham | 43% (37% to 50%) | 28% | 29% | Low, Low | 47% | 55% | 1.4 to 1.1 | 5.7 to 4.6 | 4.0 | shape_v1, unanswered_question |
| Fri 04 Dec 22:00 | Alavés v Espanyol | 52% (45% to 58%) | 27% | 21% | Low, Low | 43% | 49% | 1.5 to 0.9 | 5.1 to 4.5 | 5.0 | manager_change, shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 147 | 0.202 | 52% |
| `dc_bayes_v1_noshape` | 137 | 0.205 | 51% |
| `dc_bayes_xg_blend_v1` | 31 | 0.228 | 45% |
| `dc_bayes_xg_joint_v1` | 31 | 0.225 | 52% |
| `dc_mle_v0` | 147 | 0.202 | 52% |
| `elo_v0` | 147 | 0.200 | 54% |
| `multinomial_v1` | 147 | 0.201 | 54% |
| `ordered_logit_v1` | 147 | 0.202 | 52% |
| `random_forest_v1` | 147 | 0.200 | 54% |
| `stack_v1` | 147 | 0.201 | 54% |
| `xgboost_v1` | 147 | 0.200 | 54% |

Results so far: football_data_co_uk 136, football_data_org 11. 11 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
