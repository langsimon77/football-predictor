# Latest predictions

Updated Mon 28 Dec 2026, 09:26 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tue 29 Dec 21:30 | Tottenham v Brighton | 32% (26% to 38%) | 27% | 41% | Low, Low | 50% | 57% | 1.2 to 1.4 | 5.7 to 4.7 | 4.3 | shape_v1, unanswered_question, referee_unknown |
| Tue 29 Dec 21:30 | Hull v Leeds | 32% (24% to 40%) | 28% | 40% | Low, Low | 46% | 54% | 1.2 to 1.3 | 4.4 to 5.2 | 4.5 | shape_v1, unanswered_question, referee_unknown |
| Tue 29 Dec 22:15 | Everton v Man City | 23% (18% to 28%) | 25% | 52% | Medium, Low | 51% | 56% | 1.1 to 1.6 | 4.5 to 5.8 | 3.8 | shape_v1, unanswered_question, referee_unknown |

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
