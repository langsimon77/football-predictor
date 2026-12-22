# Latest predictions

Updated Tue 22 Dec 2026, 09:04 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| none | | | | | | | | | | | |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 209 | 0.197 | 51% |
| `dc_bayes_v1_noshape` | 199 | 0.199 | 50% |
| `dc_bayes_xg_blend_v1` | 93 | 0.200 | 47% |
| `dc_bayes_xg_joint_v1` | 93 | 0.198 | 49% |
| `dc_mle_v0` | 209 | 0.195 | 52% |
| `elo_v0` | 209 | 0.195 | 54% |
| `multinomial_v1` | 209 | 0.195 | 54% |
| `ordered_logit_v1` | 209 | 0.194 | 52% |
| `random_forest_v1` | 209 | 0.193 | 54% |
| `stack_v1` | 209 | 0.194 | 53% |
| `xgboost_v1` | 209 | 0.194 | 54% |

Results so far: football_data_co_uk 209.
