# Latest predictions

Updated Tue 08 Dec 2026, 04:35 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 09 Dec 21:00 | Rayo v Athletic | 42% (36% to 48%) | 28% | 30% | Low, Low | 47% | 54% | 1.4 to 1.1 | 5.1 to 6.1 | 4.6 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 168 | 0.202 | 49% |
| `dc_bayes_v1_noshape` | 158 | 0.205 | 49% |
| `dc_bayes_xg_blend_v1` | 52 | 0.219 | 40% |
| `dc_bayes_xg_joint_v1` | 52 | 0.216 | 44% |
| `dc_mle_v0` | 168 | 0.202 | 50% |
| `elo_v0` | 168 | 0.202 | 52% |
| `multinomial_v1` | 168 | 0.202 | 52% |
| `ordered_logit_v1` | 168 | 0.202 | 49% |
| `random_forest_v1` | 168 | 0.200 | 52% |
| `stack_v1` | 168 | 0.201 | 52% |
| `xgboost_v1` | 168 | 0.201 | 52% |

Results so far: football_data_co_uk 168.
