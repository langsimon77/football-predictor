# Latest predictions

Updated Sat 19 Dec 2026, 07:45 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 19 Dec 14:30 | Brentford v Newcastle | 44% (37% to 51%) | 25% | 31% | Low, Medium | 58% | 64% | 1.6 to 1.3 | 4.4 to 5.7 | 4.0 | shape_v1, unanswered_question, referee_unknown |
| Sat 19 Dec 15:00 | Sevilla v Racing | 57% (47% to 66%) | 22% | 21% | Low, Medium | 68% | 68% | 2.1 to 1.3 | 6.1 to 4.3 | 4.5 | shape_v1, unanswered_question |
| Sat 19 Dec 17:00 | Bournemouth v Coventry | 66% (57% to 75%) | 19% | 14% | Medium, Medium | 65% | 60% | 2.2 to 1.0 | 5.9 to 4.5 | 3.6 | shape_v1, unanswered_question, referee_unknown |
| Sat 19 Dec 17:00 | Leeds v Fulham | 41% (35% to 48%) | 29% | 30% | Low, Medium | 41% | 50% | 1.3 to 1.1 | 4.8 to 5.2 | 3.8 | shape_v1, unanswered_question, referee_unknown |
| Sat 19 Dec 17:00 | Man City v Hull | 72% (63% to 80%) | 18% | 11% | Medium, Medium | 63% | 55% | 2.3 to 0.9 | 6.2 to 4.2 | 3.5 | shape_v1, unanswered_question, referee_unknown |
| Sat 19 Dec 17:15 | Valencia v Espanyol | 42% (36% to 49%) | 30% | 28% | Low, Medium | 37% | 47% | 1.2 to 1.0 | 4.8 to 4.7 | 4.8 | shape_v1, unanswered_question |
| Sat 19 Dec 19:30 | Osasuna v Villarreal | 29% (23% to 34%) | 27% | 45% | Medium, Low | 51% | 58% | 1.2 to 1.5 | 4.0 to 5.6 | 4.7 | shape_v1, unanswered_question |
| Sat 19 Dec 19:30 | Liverpool v Tottenham | 54% (48% to 61%) | 24% | 22% | Medium, Medium | 57% | 60% | 1.8 to 1.1 | 5.4 to 5.5 | 3.8 | shape_v1, unanswered_question, referee_unknown |
| Sat 19 Dec 22:00 | Barcelona v Sociedad | 82% (76% to 87%) | 11% | 7% | Medium, Medium | 82% | 65% | 3.3 to 1.0 | 6.4 to 5.5 | 3.5 | shape_v1, unanswered_question |
| Sun 20 Dec 15:00 | Rayo v Málaga | 71% (63% to 79%) | 18% | 11% | Low, Low | 61% | 53% | 2.3 to 0.8 | 5.4 to 5.4 | 4.3 | manager_change, shape_v1, unanswered_question |
| Sun 20 Dec 16:00 | Brighton v Ipswich | 72% (65% to 79%) | 17% | 10% | Medium, Medium | 62% | 53% | 2.3 to 0.8 | 5.6 to 4.6 | 3.6 | shape_v1, unanswered_question |
| Sun 20 Dec 16:00 | Forest v Everton | 44% (37% to 50%) | 28% | 28% | Low, Medium | 44% | 52% | 1.4 to 1.1 | 5.0 to 5.0 | 3.8 | shape_v1, unanswered_question |
| Sun 20 Dec 16:00 | Sunderland v Palace | 41% (34% to 47%) | 28% | 31% | Low, Low | 46% | 54% | 1.3 to 1.1 | 5.1 to 4.3 | 4.0 | manager_change, shape_v1, unanswered_question |
| Sun 20 Dec 17:15 | Celta v Atlético | 30% (25% to 36%) | 27% | 43% | Low, Low | 52% | 59% | 1.2 to 1.5 | 3.6 to 5.2 | 4.3 | shape_v1, unanswered_question |
| Sun 20 Dec 18:30 | Arsenal v Man United | 61% (54% to 68%) | 22% | 16% | Low, Low | 55% | 55% | 1.9 to 0.9 | 5.2 to 5.4 | 3.8 | manager_change, shape_v1, unanswered_question |
| Sun 20 Dec 19:30 | Getafe v Levante | 36% (29% to 42%) | 31% | 33% | Low, High | 34% | 45% | 1.1 to 1.0 | 4.3 to 4.8 | 4.7 | shape_v1 |
| Sun 20 Dec 19:30 | Alavés v Elche | 48% (41% to 54%) | 27% | 25% | Low, Low | 45% | 52% | 1.5 to 1.0 | 4.1 to 5.0 | 4.7 | manager_change, shape_v1, unanswered_question |
| Sun 20 Dec 22:00 | Deportivo v Real Madrid | 13% (8% to 19%) | 18% | 69% | Medium, Medium | 67% | 61% | 1.0 to 2.4 | 4.4 to 6.5 | 3.8 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 189 | 0.199 | 48% |
| `dc_bayes_v1_noshape` | 179 | 0.202 | 47% |
| `dc_bayes_xg_blend_v1` | 73 | 0.207 | 40% |
| `dc_bayes_xg_joint_v1` | 73 | 0.205 | 42% |
| `dc_mle_v0` | 189 | 0.197 | 50% |
| `elo_v0` | 189 | 0.198 | 51% |
| `multinomial_v1` | 189 | 0.198 | 52% |
| `ordered_logit_v1` | 189 | 0.197 | 49% |
| `random_forest_v1` | 189 | 0.197 | 51% |
| `stack_v1` | 189 | 0.198 | 51% |
| `xgboost_v1` | 189 | 0.197 | 51% |

Results so far: football_data_co_uk 189.
