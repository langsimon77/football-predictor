# Latest predictions

Updated Sat 26 Dec 2026, 08:42 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sat 26 Dec 14:30 | Aston Villa v Leeds | 43% (36% to 50%) | 27% | 30% | Low, Low | 50% | 57% | 1.5 to 1.2 | 5.1 to 4.9 | 3.9 | shape_v1, unanswered_question |
| Sat 26 Dec 17:00 | Tottenham v Bournemouth | 37% (31% to 44%) | 27% | 36% | Low, Low | 53% | 60% | 1.4 to 1.4 | 5.4 to 5.0 | 4.4 | shape_v1, unanswered_question |
| Sat 26 Dec 17:00 | Ipswich v Brentford | 25% (19% to 32%) | 24% | 51% | Low, Low | 60% | 63% | 1.2 to 1.8 | 4.6 to 5.2 | 3.9 | manager_change, shape_v1, unanswered_question |
| Sat 26 Dec 17:00 | Everton v Sunderland | 45% (39% to 52%) | 29% | 26% | Medium, Medium | 40% | 49% | 1.3 to 1.0 | 5.3 to 4.5 | 3.8 | shape_v1, unanswered_question |
| Sat 26 Dec 17:00 | Fulham v Brighton | 31% (25% to 37%) | 28% | 41% | Low, Low | 47% | 55% | 1.2 to 1.4 | 4.8 to 5.3 | 4.0 | shape_v1, unanswered_question |
| Sat 26 Dec 19:30 | Hull v Liverpool | 24% (17% to 31%) | 24% | 52% | Low, Low | 59% | 62% | 1.2 to 1.8 | 4.0 to 6.2 | 4.1 | shape_v1, unanswered_question |
| Sat 26 Dec 22:00 | Newcastle v Man City | 27% (21% to 33%) | 25% | 48% | Medium, Medium | 58% | 63% | 1.3 to 1.7 | 5.0 to 5.2 | 4.4 | shape_v1, unanswered_question |
| Sun 27 Dec 16:00 | Coventry v Chelsea | 23% (16% to 31%) | 23% | 54% | Low, Medium | 66% | 67% | 1.3 to 2.0 | 3.9 to 6.0 | 4.2 | shape_v1, unanswered_question |
| Sun 27 Dec 18:30 | Man United v Forest | 48% (41% to 55%) | 25% | 27% | Medium, Medium | 58% | 63% | 1.7 to 1.3 | 5.7 to 4.8 | 3.9 | shape_v1, unanswered_question |
| Sun 27 Dec 21:00 | Palace v Arsenal | 17% (13% to 22%) | 24% | 59% | Medium, Low | 50% | 52% | 0.9 to 1.8 | 3.6 to 6.1 | 3.7 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 209 | 0.197 | 51% |
| `dc_bayes_v1_noshape` | 199 | 0.199 | 50% |
| `dc_bayes_xg_blend_v1` | 93 | 0.200 | 47% |
| `dc_bayes_xg_joint_v1` | 93 | 0.198 | 49% |
| `dc_mle_v0` | 209 | 0.195 | 52% |
| `elo_v0` | 209 | 0.195 | 54% |
| `multinomial_v1` | 209 | 0.195 | 54% |
| `ordered_logit_v1` | 209 | 0.194 | 52% |
| `random_forest_v1` | 209 | 0.193 | 54% |
| `stack_v1` | 209 | 0.194 | 53% |
| `xgboost_v1` | 209 | 0.194 | 54% |

Results so far: football_data_co_uk 209.
