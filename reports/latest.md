# Latest predictions

Updated Tue 01 Dec 2026, 05:11 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Tue 01 Dec 22:00 | Coventry v Ipswich | 49% (38% to 60%) | 25% | 26% | Low, Low | 59% | 63% | 1.8 to 1.3 | 5.0 to 4.5 | 3.9 | shape_v1, unanswered_question, referee_unknown |
| Wed 02 Dec 20:00 | Sociedad v Real Madrid | 21% (16% to 27%) | 22% | 57% | Medium, Medium | 68% | 68% | 1.3 to 2.1 | 5.1 to 6.0 | 4.0 | shape_v1, unanswered_question |
| Wed 02 Dec 21:30 | Chelsea v Palace | 55% (48% to 62%) | 23% | 22% | Low, Low | 64% | 65% | 2.0 to 1.2 | 5.7 to 4.1 | 3.9 | manager_change, shape_v1, unanswered_question, referee_unknown |
| Wed 02 Dec 21:30 | Hull v Forest | 30% (22% to 38%) | 28% | 42% | Low, Low | 47% | 55% | 1.2 to 1.4 | 4.6 to 5.1 | 4.2 | shape_v1, unanswered_question, referee_unknown |
| Wed 02 Dec 21:30 | Liverpool v Sunderland | 62% (55% to 69%) | 23% | 15% | Medium, Low | 52% | 52% | 1.9 to 0.8 | 6.3 to 4.1 | 3.6 | shape_v1, unanswered_question, referee_unknown |
| Wed 02 Dec 21:30 | Man City v Leeds | 60% (52% to 67%) | 23% | 17% | Medium, Medium | 55% | 56% | 1.9 to 1.0 | 5.9 to 4.6 | 3.5 | shape_v1, unanswered_question, referee_unknown |
| Wed 02 Dec 22:15 | Aston Villa v Everton | 45% (39% to 52%) | 27% | 28% | Medium, Low | 51% | 58% | 1.5 to 1.2 | 5.3 to 4.8 | 3.9 | shape_v1, unanswered_question, referee_unknown |
| Wed 02 Dec 22:15 | Bournemouth v Brighton | 40% (33% to 47%) | 26% | 34% | Low, Medium | 55% | 62% | 1.5 to 1.4 | 5.4 to 5.0 | 4.3 | shape_v1, unanswered_question, referee_unknown |
| Wed 02 Dec 22:15 | Brentford v Arsenal | 22% (17% to 27%) | 27% | 52% | Medium, Low | 45% | 51% | 0.9 to 1.5 | 4.3 to 5.6 | 4.0 | shape_v1, unanswered_question, referee_unknown |
| Wed 02 Dec 22:15 | Newcastle v Man United | 39% (32% to 46%) | 25% | 37% | Low, Low | 65% | 69% | 1.7 to 1.6 | 5.1 to 5.3 | 4.1 | manager_change, shape_v1, unanswered_question, referee_unknown |
| Wed 02 Dec 22:30 | Barcelona v Atlético | 65% (57% to 71%) | 19% | 16% | Medium, Medium | 74% | 70% | 2.5 to 1.3 | 5.9 to 5.0 | 3.9 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 136 | 0.207 | 50% |
| `dc_bayes_v1_noshape` | 126 | 0.210 | 49% |
| `dc_bayes_xg_blend_v1` | 20 | 0.273 | 30% |
| `dc_bayes_xg_joint_v1` | 20 | 0.270 | 40% |
| `dc_mle_v0` | 136 | 0.208 | 51% |
| `elo_v0` | 136 | 0.206 | 53% |
| `multinomial_v1` | 136 | 0.207 | 53% |
| `ordered_logit_v1` | 136 | 0.208 | 50% |
| `random_forest_v1` | 136 | 0.205 | 53% |
| `stack_v1` | 136 | 0.206 | 53% |
| `xgboost_v1` | 136 | 0.206 | 53% |

Results so far: football_data_co_uk 135, football_data_org 1. 1 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
