# Latest predictions

Updated Sat 12 Dec 2026, 08:09 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 12 Dec 15:00 | Levante v Alavés | 36% (30% to 43%) | 28% | 35% | Low, Low | 47% | 55% | 1.3 to 1.3 | 5.0 to 4.9 | 4.7 | shape_v1, unanswered_question |
| Sat 12 Dec 17:00 | Liverpool v Leeds | 53% (45% to 60%) | 25% | 22% | Medium, Low | 53% | 57% | 1.7 to 1.1 | 5.9 to 4.5 | 3.6 | shape_v1, unanswered_question, referee_unknown |
| Sat 12 Dec 17:00 | Fulham v Brentford | 43% (36% to 49%) | 27% | 30% | Low, Low | 50% | 57% | 1.4 to 1.2 | 5.0 to 4.8 | 4.4 | shape_v1, unanswered_question, referee_unknown |
| Sat 12 Dec 17:00 | Ipswich v Newcastle | 26% (20% to 33%) | 25% | 49% | Low, Medium | 60% | 64% | 1.3 to 1.8 | 3.9 to 5.8 | 4.3 | shape_v1, unanswered_question, referee_unknown |
| Sat 12 Dec 17:15 | Villarreal v Rayo | 53% (46% to 59%) | 24% | 23% | Medium, Medium | 57% | 60% | 1.8 to 1.1 | 5.9 to 5.3 | 4.1 | shape_v1, unanswered_question |
| Sat 12 Dec 19:30 | Man City v Chelsea | 59% (51% to 66%) | 22% | 20% | Medium, Medium | 65% | 64% | 2.1 to 1.2 | 5.2 to 5.3 | 4.0 | shape_v1, unanswered_question, referee_unknown |
| Sat 12 Dec 19:30 | Málaga v Barcelona | 5% (3% to 9%) | 10% | 85% | Low, Low | 81% | 60% | 0.9 to 3.3 | 4.6 to 6.4 | 3.8 | manager_change, shape_v1, unanswered_question |
| Sat 12 Dec 22:00 | Betis v Racing | 69% (59% to 78%) | 17% | 14% | Medium, Medium | 81% | 74% | 2.8 to 1.4 | 6.8 to 5.5 | 3.8 | shape_v1, unanswered_question |
| Sun 13 Dec 15:00 | Atlético v Valencia | 67% (60% to 72%) | 21% | 13% | Medium, Low | 52% | 49% | 2.0 to 0.8 | 5.9 to 4.0 | 4.0 | shape_v1, unanswered_question |
| Sun 13 Dec 16:00 | Arsenal v Bournemouth | 57% (50% to 64%) | 25% | 18% | Medium, Low | 46% | 49% | 1.6 to 0.8 | 5.1 to 5.1 | 3.8 | shape_v1, unanswered_question |
| Sun 13 Dec 16:00 | Sunderland v Forest | 34% (28% to 40%) | 30% | 36% | Low, Medium | 38% | 48% | 1.1 to 1.1 | 4.1 to 5.5 | 4.1 | shape_v1, unanswered_question |
| Sun 13 Dec 16:00 | Brighton v Everton | 54% (48% to 61%) | 25% | 21% | Medium, Low | 49% | 53% | 1.7 to 1.0 | 5.4 to 4.8 | 3.8 | shape_v1, unanswered_question |
| Sun 13 Dec 17:15 | Deportivo v Athletic | 31% (23% to 39%) | 27% | 42% | Low, Low | 49% | 56% | 1.2 to 1.4 | 4.8 to 5.6 | 4.6 | shape_v1, unanswered_question |
| Sun 13 Dec 18:30 | Coventry v Aston Villa | 32% (24% to 41%) | 25% | 42% | Low, Low | 60% | 65% | 1.4 to 1.6 | 4.4 to 5.6 | 4.4 | shape_v1, unanswered_question |
| Sun 13 Dec 19:30 | Sociedad v Getafe | 53% (47% to 60%) | 27% | 19% | Medium, Medium | 40% | 45% | 1.5 to 0.8 | 5.3 to 4.6 | 4.6 | shape_v1, unanswered_question |
| Sun 13 Dec 21:00 | Palace v Man United | 32% (26% to 39%) | 25% | 43% | Low, Low | 64% | 68% | 1.5 to 1.7 | 4.0 to 6.0 | 4.1 | manager_change, manager_change, shape_v1, unanswered_question |
| Sun 13 Dec 22:00 | Real Madrid v Osasuna | 77% (71% to 82%) | 15% | 8% | Medium, Medium | 68% | 55% | 2.6 to 0.8 | 6.3 to 3.9 | 3.7 | shape_v1, unanswered_question |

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
