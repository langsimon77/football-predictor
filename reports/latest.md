# Latest predictions

Updated Sat 02 Jan 2027, 09:11 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 02 Jan 14:30 | Brighton v Man United | 50% (43% to 57%) | 25% | 25% | Medium, Medium | 61% | 65% | 1.8 to 1.3 | 5.4 to 5.3 | 3.9 | shape_v1, unanswered_question |
| Sat 02 Jan 15:00 | Rayo v Atlético | 30% (24% to 37%) | 26% | 43% | Low, Medium | 56% | 62% | 1.3 to 1.6 | 4.9 to 6.1 | 5.4 | shape_v1, unanswered_question |
| Sat 02 Jan 17:00 | Arsenal v Ipswich | 83% (77% to 89%) | 12% | 4% | Medium, Medium | 63% | 41% | 2.6 to 0.5 | 6.3 to 3.9 | 3.3 | manager_change, shape_v1 |
| Sat 02 Jan 17:00 | Brentford v Palace | 51% (43% to 58%) | 25% | 24% | Medium, Medium | 59% | 62% | 1.8 to 1.2 | 6.0 to 4.0 | 3.6 | shape_v1, unanswered_question |
| Sat 02 Jan 17:00 | Sunderland v Hull | 45% (37% to 53%) | 29% | 26% | Low, Low | 43% | 51% | 1.4 to 1.0 | 4.8 to 4.6 | 4.2 | shape_v1, unanswered_question |
| Sat 02 Jan 17:00 | Liverpool v Coventry | 75% (66% to 82%) | 16% | 10% | Medium, Medium | 72% | 61% | 2.7 to 1.0 | 6.7 to 4.2 | 3.3 | shape_v1, unanswered_question |
| Sat 02 Jan 17:00 | Forest v Fulham | 44% (38% to 51%) | 28% | 27% | Medium, Medium | 45% | 53% | 1.4 to 1.1 | 5.1 to 5.0 | 3.9 | shape_v1, unanswered_question |
| Sat 02 Jan 17:15 | Levante v Valencia | 44% (37% to 51%) | 29% | 27% | Low, Medium | 42% | 51% | 1.3 to 1.0 | 4.8 to 4.5 | 6.0 | shape_v1, unanswered_question |
| Sat 02 Jan 19:30 | Sociedad v Osasuna | 51% (44% to 58%) | 26% | 24% | Medium, Low | 53% | 58% | 1.7 to 1.1 | 5.8 to 4.3 | 5.6 | shape_v1, unanswered_question |
| Sat 02 Jan 19:30 | Bournemouth v Aston Villa | 47% (41% to 54%) | 25% | 27% | Medium, Medium | 59% | 64% | 1.7 to 1.3 | 5.5 to 4.9 | 4.5 | shape_v1, unanswered_question |
| Sat 02 Jan 22:00 | Espanyol v Barcelona | 11% (7% to 15%) | 16% | 73% | Medium, Medium | 71% | 62% | 1.0 to 2.6 | 4.4 to 6.5 | 5.1 | shape_v1, unanswered_question |
| Sun 03 Jan 15:00 | Villarreal v Sevilla | 55% (48% to 62%) | 24% | 21% | Medium, Medium | 57% | 59% | 1.8 to 1.1 | 4.9 to 4.6 | 4.6 | shape_v1, unanswered_question |
| Sun 03 Jan 16:00 | Chelsea v Newcastle | 51% (44% to 59%) | 23% | 25% | Medium, Medium | 67% | 69% | 2.0 to 1.4 | 5.1 to 5.1 | 4.5 | shape_v1, unanswered_question |
| Sun 03 Jan 17:15 | Real Madrid v Getafe | 81% (75% to 86%) | 14% | 5% | Medium, Medium | 59% | 41% | 2.5 to 0.5 | 6.2 to 3.8 | 3.8 | shape_v1, unanswered_question |
| Sun 03 Jan 18:30 | Man City v Tottenham | 59% (52% to 66%) | 23% | 17% | Medium, Low | 55% | 56% | 1.9 to 1.0 | 5.3 to 5.6 | 3.7 | shape_v1, unanswered_question |
| Sun 03 Jan 19:30 | Málaga v Elche | 26% (19% to 34%) | 27% | 48% | Low, Low | 52% | 58% | 1.1 to 1.6 | 4.1 to 5.0 | 4.8 | manager_change, manager_change, shape_v1, unanswered_question |
| Sun 03 Jan 19:30 | Racing v Athletic | 28% (20% to 37%) | 24% | 48% | Low, Medium | 65% | 68% | 1.4 to 1.8 | 4.3 to 7.0 | 5.5 | shape_v1, unanswered_question |
| Sun 03 Jan 22:00 | Celta v Deportivo | 52% (43% to 61%) | 26% | 21% | Low, Low | 48% | 53% | 1.6 to 1.0 | 4.5 to 4.7 | 5.4 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 230 | 0.196 | 52% |
| `dc_bayes_v1_noshape` | 220 | 0.198 | 52% |
| `dc_bayes_xg_blend_v1` | 114 | 0.198 | 51% |
| `dc_bayes_xg_joint_v1` | 114 | 0.195 | 53% |
| `dc_mle_v0` | 230 | 0.194 | 53% |
| `elo_v0` | 230 | 0.195 | 53% |
| `multinomial_v1` | 230 | 0.193 | 54% |
| `ordered_logit_v1` | 230 | 0.194 | 52% |
| `random_forest_v1` | 230 | 0.193 | 53% |
| `stack_v1` | 230 | 0.194 | 53% |
| `xgboost_v1` | 230 | 0.193 | 53% |

Results so far: football_data_co_uk 229, football_data_org 1. 1 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
