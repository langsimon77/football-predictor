# Latest predictions

Updated Mon 21 Dec 2026, 08:22 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 21 Dec 22:00 | Athletic v Betis | 44% (37% to 51%) | 26% | 30% | Low, Medium | 56% | 62% | 1.6 to 1.3 | 5.8 to 4.7 | 4.3 | shape_v1, unanswered_question |
| Mon 21 Dec 22:00 | Chelsea v Aston Villa | 48% (41% to 55%) | 24% | 28% | Medium, Medium | 66% | 68% | 1.9 to 1.4 | 5.1 to 5.1 | 4.7 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 207 | 0.196 | 51% |
| `dc_bayes_v1_noshape` | 197 | 0.198 | 50% |
| `dc_bayes_xg_blend_v1` | 91 | 0.198 | 47% |
| `dc_bayes_xg_joint_v1` | 91 | 0.196 | 49% |
| `dc_mle_v0` | 207 | 0.194 | 52% |
| `elo_v0` | 207 | 0.194 | 54% |
| `multinomial_v1` | 207 | 0.194 | 54% |
| `ordered_logit_v1` | 207 | 0.193 | 52% |
| `random_forest_v1` | 207 | 0.193 | 54% |
| `stack_v1` | 207 | 0.194 | 53% |
| `xgboost_v1` | 207 | 0.193 | 54% |

Results so far: football_data_co_uk 189, football_data_org 18. 18 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
