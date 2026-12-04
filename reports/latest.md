# Latest predictions

Updated Fri 04 Dec 2026, 03:30 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 04 Dec 22:00 | Alavés v Espanyol | 52% (45% to 58%) | 27% | 21% | Low, Low | 43% | 49% | 1.5 to 0.9 | 5.1 to 4.5 | 5.0 | manager_change, shape_v1, unanswered_question |
| Sat 05 Dec 14:30 | Chelsea v Liverpool | 35% (29% to 42%) | 25% | 40% | Low, Medium | 65% | 69% | 1.6 to 1.7 | 4.9 to 5.6 | 4.4 | shape_v1, unanswered_question, referee_unknown |
| Sat 05 Dec 15:00 | Racing v Deportivo | 48% (36% to 60%) | 23% | 29% | Low, Low | 70% | 72% | 2.0 to 1.5 | 5.0 to 6.1 | 4.4 | manager_change, shape_v1, unanswered_question |
| Sat 05 Dec 17:00 | Aston Villa v Palace | 52% (45% to 59%) | 24% | 24% | Low, Low | 59% | 62% | 1.8 to 1.2 | 5.7 to 4.3 | 3.8 | manager_change, shape_v1, unanswered_question, referee_unknown |
| Sat 05 Dec 17:00 | Bournemouth v Hull | 63% (53% to 71%) | 22% | 16% | Medium, Low | 57% | 56% | 2.0 to 0.9 | 5.2 to 4.9 | 3.9 | shape_v1, unanswered_question, referee_unknown |
| Sat 05 Dec 17:00 | Leeds v Ipswich | 63% (54% to 71%) | 22% | 15% | Medium, Low | 57% | 55% | 2.0 to 0.9 | 5.5 to 4.4 | 3.7 | shape_v1, unanswered_question, referee_unknown |
| Sat 05 Dec 17:00 | Man United v Coventry | 60% (50% to 69%) | 21% | 18% | Low, Low | 65% | 64% | 2.1 to 1.1 | 5.8 to 4.6 | 3.6 | manager_change, shape_v1, unanswered_question, referee_unknown |
| Sat 05 Dec 17:15 | Rayo v Levante | 55% (47% to 62%) | 25% | 21% | Medium, Low | 53% | 56% | 1.7 to 1.0 | 5.2 to 5.5 | 4.2 | shape_v1, unanswered_question |
| Sat 05 Dec 19:30 | Villarreal v Sociedad | 56% (49% to 63%) | 23% | 21% | Medium, Medium | 62% | 63% | 2.0 to 1.2 | 5.4 to 5.5 | 4.1 | shape_v1, unanswered_question |
| Sat 05 Dec 19:30 | Forest v Brighton | 32% (26% to 38%) | 28% | 40% | Low, Low | 48% | 56% | 1.2 to 1.4 | 4.8 to 5.4 | 4.2 | shape_v1, unanswered_question, referee_unknown |
| Sat 05 Dec 22:00 | Brentford v Man City | 26% (20% to 32%) | 25% | 49% | Medium, Medium | 57% | 62% | 1.2 to 1.7 | 4.2 to 5.9 | 4.0 | shape_v1, unanswered_question, referee_unknown |
| Sat 05 Dec 22:00 | Barcelona v Celta | 78% (71% to 83%) | 14% | 8% | High, High | 72% | 58% | 2.7 to 0.9 | 6.1 to 3.8 | 3.5 | shape_v1 |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 148 | 0.201 | 51% |
| `dc_bayes_v1_noshape` | 138 | 0.204 | 51% |
| `dc_bayes_xg_blend_v1` | 32 | 0.225 | 44% |
| `dc_bayes_xg_joint_v1` | 32 | 0.222 | 50% |
| `dc_mle_v0` | 148 | 0.202 | 52% |
| `elo_v0` | 148 | 0.200 | 54% |
| `multinomial_v1` | 148 | 0.201 | 54% |
| `ordered_logit_v1` | 148 | 0.202 | 51% |
| `random_forest_v1` | 148 | 0.199 | 54% |
| `stack_v1` | 148 | 0.200 | 54% |
| `xgboost_v1` | 148 | 0.200 | 54% |

Results so far: football_data_co_uk 147, football_data_org 1. 1 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
