# Latest predictions

Updated Mon 14 Dec 2026, 05:59 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 14 Dec 22:00 | Espanyol v Celta | 34% (28% to 40%) | 29% | 37% | Low, Medium | 42% | 51% | 1.1 to 1.2 | 3.9 to 4.4 | 4.8 | shape_v1, unanswered_question |
| Mon 14 Dec 22:00 | Hull v Tottenham | 31% (24% to 39%) | 27% | 42% | Low, Low | 50% | 58% | 1.2 to 1.4 | 3.9 to 6.0 | 4.2 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 187 | 0.199 | 49% |
| `dc_bayes_v1_noshape` | 177 | 0.201 | 48% |
| `dc_bayes_xg_blend_v1` | 71 | 0.207 | 41% |
| `dc_bayes_xg_joint_v1` | 71 | 0.204 | 44% |
| `dc_mle_v0` | 187 | 0.197 | 50% |
| `elo_v0` | 187 | 0.198 | 51% |
| `multinomial_v1` | 187 | 0.198 | 52% |
| `ordered_logit_v1` | 187 | 0.197 | 49% |
| `random_forest_v1` | 187 | 0.197 | 51% |
| `stack_v1` | 187 | 0.198 | 51% |
| `xgboost_v1` | 187 | 0.197 | 51% |

Results so far: football_data_co_uk 169, football_data_org 18. 18 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
