# Latest predictions

Updated Mon 30 Nov 2026, 11:01 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 30 Nov 22:00 | Espanyol v Getafe | 44% (38% to 50%) | 31% | 24% | Low, Low | 31% | 41% | 1.2 to 0.8 | 4.3 to 4.6 | 5.2 | manager_change, shape_v1, unanswered_question |
| Tue 01 Dec 22:00 | Coventry v Ipswich | 49% (38% to 60%) | 25% | 26% | Low, Low | 59% | 63% | 1.8 to 1.3 | 5.0 to 4.5 | 3.9 | shape_v1, unanswered_question, referee_unknown |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 135 | 0.207 | 50% |
| `dc_bayes_v1_noshape` | 125 | 0.211 | 50% |
| `dc_bayes_xg_blend_v1` | 19 | 0.280 | 32% |
| `dc_bayes_xg_joint_v1` | 19 | 0.277 | 42% |
| `dc_mle_v0` | 135 | 0.208 | 51% |
| `elo_v0` | 135 | 0.206 | 53% |
| `multinomial_v1` | 135 | 0.208 | 53% |
| `ordered_logit_v1` | 135 | 0.209 | 50% |
| `random_forest_v1` | 135 | 0.206 | 53% |
| `stack_v1` | 135 | 0.207 | 53% |
| `xgboost_v1` | 135 | 0.207 | 53% |

Results so far: football_data_co_uk 135.
