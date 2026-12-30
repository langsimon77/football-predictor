# Latest predictions

Updated Wed 30 Dec 2026, 09:19 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Wed 30 Dec 21:30 | Newcastle v Forest | 43% (36% to 49%) | 27% | 30% | Low, Low | 51% | 58% | 1.5 to 1.2 | 5.8 to 4.4 | 4.0 | shape_v1, unanswered_question, referee_unknown |
| Wed 30 Dec 21:30 | Man United v Sunderland | 55% (47% to 62%) | 24% | 21% | Medium, Low | 55% | 58% | 1.8 to 1.1 | 6.2 to 4.1 | 3.8 | shape_v1, unanswered_question, referee_unknown |
| Wed 30 Dec 21:30 | Coventry v Brentford | 29% (22% to 37%) | 25% | 46% | Low, Low | 59% | 63% | 1.3 to 1.7 | 4.7 to 5.1 | 3.7 | shape_v1, unanswered_question, referee_unknown |
| Wed 30 Dec 21:30 | Palace v Bournemouth | 30% (25% to 36%) | 26% | 44% | Medium, Medium | 57% | 63% | 1.3 to 1.6 | 3.4 to 6.4 | 4.2 | shape_v1, unanswered_question, referee_unknown |
| Wed 30 Dec 21:30 | Fulham v Arsenal | 20% (15% to 25%) | 27% | 53% | Medium, Medium | 41% | 47% | 0.8 to 1.5 | 4.5 to 5.4 | 3.7 | shape_v1, unanswered_question, referee_unknown |
| Wed 30 Dec 22:15 | Ipswich v Chelsea | 19% (14% to 26%) | 22% | 59% | Low, Low | 63% | 63% | 1.2 to 2.0 | 4.0 to 5.9 | 4.3 | manager_change, shape_v1, unanswered_question, referee_unknown |
| Wed 30 Dec 22:15 | Aston Villa v Liverpool | 35% (29% to 41%) | 25% | 40% | Low, Medium | 61% | 66% | 1.5 to 1.6 | 4.5 to 5.9 | 4.3 | shape_v1, unanswered_question, referee_unknown |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 222 | 0.197 | 51% |
| `dc_bayes_v1_noshape` | 212 | 0.199 | 50% |
| `dc_bayes_xg_blend_v1` | 106 | 0.200 | 48% |
| `dc_bayes_xg_joint_v1` | 106 | 0.198 | 50% |
| `dc_mle_v0` | 222 | 0.195 | 52% |
| `elo_v0` | 222 | 0.196 | 53% |
| `multinomial_v1` | 222 | 0.195 | 53% |
| `ordered_logit_v1` | 222 | 0.195 | 51% |
| `random_forest_v1` | 222 | 0.194 | 53% |
| `stack_v1` | 222 | 0.195 | 52% |
| `xgboost_v1` | 222 | 0.195 | 53% |

Results so far: football_data_co_uk 219, football_data_org 3. 3 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
