# Latest predictions

Updated Sun 29 Nov 2026, 09:58 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 29 Nov 14:00 | Everton v Liverpool | 29% (23% to 35%) | 27% | 45% | Medium, Low | 53% | 59% | 1.2 to 1.5 | 4.2 to 6.1 | 4.4 | shape_v1, unanswered_question |
| Sun 29 Nov 15:00 | Valencia v Osasuna | 39% (33% to 45%) | 31% | 30% | Low, Medium | 36% | 46% | 1.2 to 1.0 | 4.5 to 4.7 | 4.7 | shape_v1, unanswered_question |
| Sun 29 Nov 16:05 | Brighton v Newcastle | 55% (48% to 62%) | 23% | 21% | Medium, Medium | 61% | 63% | 1.9 to 1.2 | 5.1 to 5.1 | 4.1 | shape_v1, unanswered_question |
| Sun 29 Nov 16:05 | Palace v Hull | 52% (43% to 62%) | 25% | 22% | Low, Low | 52% | 57% | 1.7 to 1.1 | 4.5 to 5.1 | 3.9 | manager_change, shape_v1, unanswered_question |
| Sun 29 Nov 16:05 | Fulham v Bournemouth | 36% (30% to 43%) | 28% | 36% | Low, Low | 49% | 57% | 1.3 to 1.3 | 5.1 to 5.2 | 4.2 | shape_v1, unanswered_question |
| Sun 29 Nov 16:05 | Sunderland v Tottenham | 35% (28% to 42%) | 29% | 36% | Low, Medium | 43% | 52% | 1.2 to 1.2 | 4.0 to 6.0 | 4.3 | shape_v1, unanswered_question |
| Sun 29 Nov 17:15 | Deportivo v Barcelona | 14% (9% to 20%) | 19% | 68% | Medium, Medium | 69% | 64% | 1.1 to 2.4 | 4.6 to 6.4 | 3.8 | shape_v1, unanswered_question |
| Sun 29 Nov 18:30 | Arsenal v Man City | 47% (40% to 54%) | 28% | 25% | Medium, Medium | 43% | 51% | 1.4 to 1.0 | 4.7 to 5.6 | 3.9 | shape_v1, unanswered_question |
| Sun 29 Nov 19:30 | Celta v Villarreal | 37% (30% to 43%) | 28% | 36% | Low, Low | 51% | 58% | 1.3 to 1.3 | 3.9 to 4.9 | 4.5 | shape_v1, unanswered_question |
| Sun 29 Nov 22:00 | Sociedad v Sevilla | 48% (41% to 55%) | 26% | 26% | Medium, Low | 52% | 58% | 1.6 to 1.1 | 5.3 to 4.7 | 4.7 | shape_v1, unanswered_question |
| Mon 30 Nov 22:00 | Espanyol v Getafe | 44% (38% to 50%) | 31% | 24% | Low, Low | 31% | 41% | 1.2 to 0.8 | 4.3 to 4.6 | 5.2 | manager_change, shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 125 | 0.203 | 53% |
| `dc_bayes_v1_noshape` | 115 | 0.207 | 52% |
| `dc_bayes_xg_blend_v1` | 9 | 0.308 | 44% |
| `dc_bayes_xg_joint_v1` | 9 | 0.304 | 44% |
| `dc_mle_v0` | 125 | 0.205 | 54% |
| `elo_v0` | 125 | 0.203 | 54% |
| `multinomial_v1` | 125 | 0.205 | 54% |
| `ordered_logit_v1` | 125 | 0.206 | 54% |
| `random_forest_v1` | 125 | 0.202 | 54% |
| `stack_v1` | 125 | 0.204 | 54% |
| `xgboost_v1` | 125 | 0.204 | 54% |

Results so far: football_data_co_uk 116, football_data_org 9. 9 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
