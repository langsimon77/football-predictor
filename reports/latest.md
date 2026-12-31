# Latest predictions

Updated Thu 31 Dec 2026, 09:24 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 01 Jan 22:00 | Leeds v Everton | 46% (39% to 53%) | 28% | 26% | Medium, Medium | 43% | 51% | 1.4 to 1.0 | 4.9 to 5.0 | 3.8 | shape_v1, unanswered_question, referee_unknown |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 229 | 0.196 | 52% |
| `dc_bayes_v1_noshape` | 219 | 0.198 | 52% |
| `dc_bayes_xg_blend_v1` | 113 | 0.198 | 50% |
| `dc_bayes_xg_joint_v1` | 113 | 0.196 | 52% |
| `dc_mle_v0` | 229 | 0.194 | 52% |
| `elo_v0` | 229 | 0.195 | 53% |
| `multinomial_v1` | 229 | 0.193 | 54% |
| `ordered_logit_v1` | 229 | 0.194 | 52% |
| `random_forest_v1` | 229 | 0.193 | 53% |
| `stack_v1` | 229 | 0.194 | 53% |
| `xgboost_v1` | 229 | 0.194 | 53% |

Results so far: football_data_co_uk 219, football_data_org 10. 10 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
