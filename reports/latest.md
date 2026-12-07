# Latest predictions

Updated Mon 07 Dec 2026, 10:58 Juba time. Primary model: `dc_bayes_v1` (Bayesian Dixon-Coles with shots on target). Probabilities are locked and never edited. The range after the home-win chance is the model's 80% interval. Tier: how far to trust the home, draw, away forecast, then over 2.5 goals (High, Medium, Low; see `docs/LEARN.md` chapter 4).

## Locked, not yet played

| Kickoff (Juba) | Match | Home (80% range) | Draw | Away | Tier | Over 2.5 | BTTS | Exp. goals | Exp. corners | Exp. yellows | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon 07 Dec 22:00 | Sevilla v Málaga | 63% (54% to 71%) | 22% | 15% | Medium, Low | 54% | 53% | 1.9 to 0.9 | 4.9 to 4.3 | 5.8 | shape_v1, unanswered_question |

## Scored so far

Lower RPS is better; 0 is perfect.

| Model | Matches | Mean RPS | Top pick right |
|---|---|---|---|
| `dc_bayes_v1` | 167 | 0.203 | 49% |
| `dc_bayes_v1_noshape` | 157 | 0.206 | 48% |
| `dc_bayes_xg_blend_v1` | 51 | 0.221 | 39% |
| `dc_bayes_xg_joint_v1` | 51 | 0.219 | 43% |
| `dc_mle_v0` | 167 | 0.202 | 50% |
| `elo_v0` | 167 | 0.202 | 51% |
| `multinomial_v1` | 167 | 0.203 | 51% |
| `ordered_logit_v1` | 167 | 0.202 | 49% |
| `random_forest_v1` | 167 | 0.201 | 51% |
| `stack_v1` | 167 | 0.202 | 51% |
| `xgboost_v1` | 167 | 0.202 | 51% |

Results so far: football_data_co_uk 148, football_data_org 19. 19 still wait for football-data.co.uk, so their corners and cards are scored only if Lang entered them.
