# Latest predictions

Updated Fri 11 Dec 2026, 08:10 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fri 11 Dec 22:00 | Elche v Sevilla | 39% (33% to 46%) | 28% | 33% | Low, Low | 49% | 56% | 1.4 to 1.2 | 4.2 to 4.1 | 5.1 | shape_v1, unanswered_question |
| Sat 12 Dec 15:00 | Levante v Alavés | 36% (30% to 43%) | 28% | 35% | Low, Low | 47% | 55% | 1.3 to 1.3 | 5.0 to 4.9 | 4.7 | shape_v1, unanswered_question |
| Sat 12 Dec 17:00 | Fulham v Brentford | 43% (36% to 49%) | 27% | 30% | Low, Low | 50% | 57% | 1.4 to 1.2 | 5.0 to 4.8 | 4.4 | shape_v1, unanswered_question, referee_unknown |
| Sat 12 Dec 17:00 | Ipswich v Newcastle | 26% (20% to 33%) | 25% | 49% | Low, Medium | 60% | 64% | 1.3 to 1.8 | 3.9 to 5.8 | 4.3 | shape_v1, unanswered_question, referee_unknown |
| Sat 12 Dec 17:00 | Liverpool v Leeds | 53% (45% to 60%) | 25% | 22% | Medium, Low | 53% | 57% | 1.7 to 1.1 | 5.9 to 4.5 | 3.6 | shape_v1, unanswered_question, referee_unknown |
| Sat 12 Dec 17:15 | Villarreal v Rayo | 53% (46% to 59%) | 24% | 23% | Medium, Medium | 57% | 60% | 1.8 to 1.1 | 5.9 to 5.3 | 4.1 | shape_v1, unanswered_question |
| Sat 12 Dec 19:30 | Man City v Chelsea | 59% (51% to 66%) | 22% | 20% | Medium, Medium | 65% | 64% | 2.1 to 1.2 | 5.2 to 5.3 | 4.0 | shape_v1, unanswered_question, referee_unknown |
| Sat 12 Dec 19:30 | Málaga v Barcelona | 5% (3% to 9%) | 10% | 85% | Low, Low | 81% | 60% | 0.9 to 3.3 | 4.6 to 6.4 | 3.8 | manager_change, shape_v1, unanswered_question |
| Sat 12 Dec 22:00 | Betis v Racing | 69% (59% to 78%) | 17% | 14% | Medium, Medium | 81% | 74% | 2.8 to 1.4 | 6.8 to 5.5 | 3.8 | shape_v1, unanswered_question |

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
