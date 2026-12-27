# Latest predictions

Updated Sun 27 Dec 2026, 08:36 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 27 Dec 16:00 | Coventry v Chelsea | 23% (16% to 31%) | 23% | 54% | Low, Medium | 66% | 67% | 1.3 to 2.0 | 3.9 to 6.0 | 4.2 | shape_v1, unanswered_question |
| Sun 27 Dec 18:30 | Man United v Forest | 48% (41% to 55%) | 25% | 27% | Medium, Medium | 58% | 63% | 1.7 to 1.3 | 5.7 to 4.8 | 3.9 | shape_v1, unanswered_question |
| Sun 27 Dec 21:00 | Palace v Arsenal | 17% (13% to 22%) | 24% | 59% | Medium, Low | 50% | 52% | 0.9 to 1.8 | 3.6 to 6.1 | 3.7 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 216 | 0.198 | 51% |
| `dc_bayes_v1_noshape` | 206 | 0.199 | 50% |
| `dc_bayes_xg_blend_v1` | 100 | 0.202 | 48% |
| `dc_bayes_xg_joint_v1` | 100 | 0.199 | 50% |
| `dc_mle_v0` | 216 | 0.196 | 52% |
| `elo_v0` | 216 | 0.196 | 53% |
| `multinomial_v1` | 216 | 0.195 | 54% |
| `ordered_logit_v1` | 216 | 0.195 | 52% |
| `random_forest_v1` | 216 | 0.194 | 53% |
| `stack_v1` | 216 | 0.195 | 53% |
| `xgboost_v1` | 216 | 0.195 | 53% |

Results so far: football_data_co_uk 209, football_data_org 7. 7 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
