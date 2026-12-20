# Latest predictions

Updated Sun 20 Dec 2026, 07:40 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 20 Dec 15:00 | Rayo v Málaga | 71% (63% to 79%) | 18% | 11% | Low, Low | 61% | 53% | 2.3 to 0.8 | 5.4 to 5.4 | 4.3 | manager_change, shape_v1, unanswered_question |
| Sun 20 Dec 16:00 | Brighton v Ipswich | 72% (65% to 79%) | 17% | 10% | Medium, Medium | 62% | 53% | 2.3 to 0.8 | 5.6 to 4.6 | 3.6 | shape_v1, unanswered_question |
| Sun 20 Dec 16:00 | Forest v Everton | 44% (37% to 50%) | 28% | 28% | Low, Medium | 44% | 52% | 1.4 to 1.1 | 5.0 to 5.0 | 3.8 | shape_v1, unanswered_question |
| Sun 20 Dec 16:00 | Sunderland v Palace | 41% (34% to 47%) | 28% | 31% | Low, Low | 46% | 54% | 1.3 to 1.1 | 5.1 to 4.3 | 4.0 | manager_change, shape_v1, unanswered_question |
| Sun 20 Dec 17:15 | Celta v Atlético | 30% (25% to 36%) | 27% | 43% | Low, Low | 52% | 59% | 1.2 to 1.5 | 3.6 to 5.2 | 4.3 | shape_v1, unanswered_question |
| Sun 20 Dec 18:30 | Arsenal v Man United | 61% (54% to 68%) | 22% | 16% | Low, Low | 55% | 55% | 1.9 to 0.9 | 5.2 to 5.4 | 3.8 | manager_change, shape_v1, unanswered_question |
| Sun 20 Dec 19:30 | Alavés v Elche | 48% (41% to 54%) | 27% | 25% | Low, Low | 45% | 52% | 1.5 to 1.0 | 4.1 to 5.0 | 4.7 | manager_change, shape_v1, unanswered_question |
| Sun 20 Dec 19:30 | Getafe v Levante | 36% (29% to 42%) | 31% | 33% | Low, High | 34% | 45% | 1.1 to 1.0 | 4.3 to 4.8 | 4.7 | shape_v1 |
| Sun 20 Dec 22:00 | Deportivo v Real Madrid | 13% (8% to 19%) | 18% | 69% | Medium, Medium | 67% | 61% | 1.0 to 2.4 | 4.4 to 6.5 | 3.8 | shape_v1, unanswered_question |
| Mon 21 Dec 22:00 | Athletic v Betis | 44% (37% to 51%) | 26% | 30% | Low, Medium | 56% | 62% | 1.6 to 1.3 | 5.8 to 4.7 | 4.3 | shape_v1, unanswered_question |
| Mon 21 Dec 22:00 | Chelsea v Aston Villa | 48% (41% to 55%) | 24% | 28% | Medium, Medium | 66% | 68% | 1.9 to 1.4 | 5.1 to 5.1 | 4.7 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 193 | 0.199 | 49% |
| `dc_bayes_v1_noshape` | 183 | 0.201 | 48% |
| `dc_bayes_xg_blend_v1` | 77 | 0.206 | 42% |
| `dc_bayes_xg_joint_v1` | 77 | 0.203 | 44% |
| `dc_mle_v0` | 193 | 0.196 | 50% |
| `elo_v0` | 193 | 0.198 | 52% |
| `multinomial_v1` | 193 | 0.197 | 52% |
| `ordered_logit_v1` | 193 | 0.196 | 50% |
| `random_forest_v1` | 193 | 0.196 | 52% |
| `stack_v1` | 193 | 0.197 | 51% |
| `xgboost_v1` | 193 | 0.197 | 52% |

Results so far: football_data_co_uk 189, football_data_org 4. 4 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
