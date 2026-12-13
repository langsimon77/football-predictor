# Latest predictions

Updated Sun 13 Dec 2026, 06:54 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 13 Dec 15:00 | Atlético v Valencia | 67% (60% to 72%) | 21% | 13% | Medium, Low | 52% | 49% | 2.0 to 0.8 | 5.9 to 4.0 | 4.0 | shape_v1, unanswered_question |
| Sun 13 Dec 16:00 | Sunderland v Forest | 34% (28% to 40%) | 30% | 36% | Low, Medium | 38% | 48% | 1.1 to 1.1 | 4.1 to 5.5 | 4.1 | shape_v1, unanswered_question |
| Sun 13 Dec 16:00 | Arsenal v Bournemouth | 57% (50% to 64%) | 25% | 18% | Medium, Low | 46% | 49% | 1.6 to 0.8 | 5.1 to 5.1 | 3.8 | shape_v1, unanswered_question |
| Sun 13 Dec 16:00 | Brighton v Everton | 54% (48% to 61%) | 25% | 21% | Medium, Low | 49% | 53% | 1.7 to 1.0 | 5.4 to 4.8 | 3.8 | shape_v1, unanswered_question |
| Sun 13 Dec 17:15 | Deportivo v Athletic | 31% (23% to 39%) | 27% | 42% | Low, Low | 49% | 56% | 1.2 to 1.4 | 4.8 to 5.6 | 4.6 | shape_v1, unanswered_question |
| Sun 13 Dec 18:30 | Coventry v Aston Villa | 32% (24% to 41%) | 25% | 42% | Low, Low | 60% | 65% | 1.4 to 1.6 | 4.4 to 5.6 | 4.4 | shape_v1, unanswered_question |
| Sun 13 Dec 19:30 | Sociedad v Getafe | 53% (47% to 60%) | 27% | 19% | Medium, Medium | 40% | 45% | 1.5 to 0.8 | 5.3 to 4.6 | 4.6 | shape_v1, unanswered_question |
| Sun 13 Dec 21:00 | Palace v Man United | 32% (26% to 39%) | 25% | 43% | Low, Low | 64% | 68% | 1.5 to 1.7 | 4.0 to 6.0 | 4.1 | manager_change, manager_change, shape_v1, unanswered_question |
| Sun 13 Dec 22:00 | Real Madrid v Osasuna | 77% (71% to 82%) | 15% | 8% | Medium, Medium | 68% | 55% | 2.6 to 0.8 | 6.3 to 3.9 | 3.7 | shape_v1, unanswered_question |
| Mon 14 Dec 22:00 | Espanyol v Celta | 34% (28% to 40%) | 29% | 37% | Low, Medium | 42% | 51% | 1.1 to 1.2 | 3.9 to 4.4 | 4.8 | shape_v1, unanswered_question |
| Mon 14 Dec 22:00 | Hull v Tottenham | 31% (24% to 39%) | 27% | 42% | Low, Low | 50% | 58% | 1.2 to 1.4 | 3.9 to 6.0 | 4.2 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 178 | 0.201 | 48% |
| `dc_bayes_v1_noshape` | 168 | 0.204 | 48% |
| `dc_bayes_xg_blend_v1` | 62 | 0.213 | 39% |
| `dc_bayes_xg_joint_v1` | 62 | 0.211 | 42% |
| `dc_mle_v0` | 178 | 0.200 | 49% |
| `elo_v0` | 178 | 0.200 | 51% |
| `multinomial_v1` | 178 | 0.200 | 52% |
| `ordered_logit_v1` | 178 | 0.200 | 49% |
| `random_forest_v1` | 178 | 0.199 | 51% |
| `stack_v1` | 178 | 0.200 | 51% |
| `xgboost_v1` | 178 | 0.199 | 51% |

Results so far: football_data_co_uk 169, football_data_org 9. 9 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
