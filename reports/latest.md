# Latest predictions

Updated Thu 10 Dec 2026, 05:40 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 11 Dec 22:00 | Elche v Sevilla | 39% (33% to 46%) | 28% | 33% | Low, Low | 49% | 56% | 1.4 to 1.2 | 4.2 to 4.1 | 5.1 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 169 | 0.203 | 49% |
| `dc_bayes_v1_noshape` | 159 | 0.206 | 48% |
| `dc_bayes_xg_blend_v1` | 53 | 0.221 | 40% |
| `dc_bayes_xg_joint_v1` | 53 | 0.218 | 43% |
| `dc_mle_v0` | 169 | 0.202 | 50% |
| `elo_v0` | 169 | 0.203 | 51% |
| `multinomial_v1` | 169 | 0.203 | 51% |
| `ordered_logit_v1` | 169 | 0.202 | 49% |
| `random_forest_v1` | 169 | 0.201 | 51% |
| `stack_v1` | 169 | 0.202 | 51% |
| `xgboost_v1` | 169 | 0.202 | 51% |

Results so far: football_data_co_uk 169.
