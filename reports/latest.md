# Latest predictions

Updated Thu 17 Dec 2026, 08:39 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| none | | | | | | | | | | | |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 189 | 0.199 | 48% |
| `dc_bayes_v1_noshape` | 179 | 0.202 | 47% |
| `dc_bayes_xg_blend_v1` | 73 | 0.207 | 40% |
| `dc_bayes_xg_joint_v1` | 73 | 0.205 | 42% |
| `dc_mle_v0` | 189 | 0.197 | 50% |
| `elo_v0` | 189 | 0.198 | 51% |
| `multinomial_v1` | 189 | 0.198 | 52% |
| `ordered_logit_v1` | 189 | 0.197 | 49% |
| `random_forest_v1` | 189 | 0.197 | 51% |
| `stack_v1` | 189 | 0.198 | 51% |
| `xgboost_v1` | 189 | 0.197 | 51% |

Results so far: football_data_co_uk 189.
