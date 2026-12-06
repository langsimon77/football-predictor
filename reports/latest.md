# Latest predictions

Updated Sun 06 Dec 2026, 10:13 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sun 06 Dec 15:00 | Osasuna v Elche | 42% (36% to 49%) | 28% | 30% | Low, Low | 46% | 54% | 1.4 to 1.1 | 4.1 to 4.6 | 4.7 | shape_v1, unanswered_question |
| Sun 06 Dec 16:00 | Everton v Fulham | 39% (33% to 46%) | 29% | 32% | Low, Medium | 42% | 51% | 1.3 to 1.1 | 4.5 to 5.4 | 3.7 | shape_v1, unanswered_question |
| Sun 06 Dec 16:00 | Newcastle v Sunderland | 50% (43% to 57%) | 26% | 24% | Medium, Low | 48% | 54% | 1.6 to 1.0 | 5.5 to 4.3 | 4.3 | shape_v1, unanswered_question |
| Sun 06 Dec 17:15 | Athletic v Real Madrid | 24% (19% to 29%) | 24% | 52% | Medium, Medium | 59% | 62% | 1.2 to 1.8 | 4.7 to 5.9 | 3.9 | shape_v1, unanswered_question |
| Sun 06 Dec 18:30 | Tottenham v Arsenal | 22% (18% to 28%) | 28% | 50% | Medium, Medium | 41% | 48% | 0.9 to 1.4 | 5.6 to 4.6 | 4.3 | shape_v1, unanswered_question |
| Sun 06 Dec 19:30 | Getafe v Valencia | 36% (31% to 42%) | 34% | 29% | Low, Medium | 25% | 36% | 0.9 to 0.8 | 4.3 to 4.5 | 5.0 | shape_v1, unanswered_question |
| Sun 06 Dec 22:00 | Atlético v Betis | 57% (50% to 64%) | 23% | 21% | Medium, Medium | 63% | 64% | 2.0 to 1.2 | 5.7 to 4.7 | 3.9 | shape_v1, unanswered_question |
| Mon 07 Dec 22:00 | Sevilla v Málaga | 63% (54% to 71%) | 22% | 15% | Medium, Low | 54% | 53% | 1.9 to 0.9 | 4.9 to 4.3 | 5.8 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 160 | 0.200 | 51% |
| `dc_bayes_v1_noshape` | 150 | 0.203 | 50% |
| `dc_bayes_xg_blend_v1` | 44 | 0.215 | 43% |
| `dc_bayes_xg_joint_v1` | 44 | 0.212 | 48% |
| `dc_mle_v0` | 160 | 0.200 | 51% |
| `elo_v0` | 160 | 0.199 | 53% |
| `multinomial_v1` | 160 | 0.200 | 53% |
| `ordered_logit_v1` | 160 | 0.199 | 51% |
| `random_forest_v1` | 160 | 0.198 | 53% |
| `stack_v1` | 160 | 0.199 | 53% |
| `xgboost_v1` | 160 | 0.198 | 53% |

Results so far: football_data_co_uk 148, football_data_org 12. 12 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
