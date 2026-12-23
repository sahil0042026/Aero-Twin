
# AeroTwin – Thermal Baseline Model Evaluation

## Dataset
- Total thermal measurements: 3612
- Training measurements: 3024
- Testing measurements: 588
- Split method: Grouped by experimental test
- Held-out tests: TF040213, TF220113, TF230113

## Model comparison

| Metric | Linear Regression | Spatial Regression |
|---|---:|---:|
| MAE | 127.3047 | 118.0578 |
| RMSE | 159.4077 | 152.6828 |
| R2 | -0.0624 | 0.0254 |

## Spatial model performance by blade side

| Metric | Suction | Pressure |
|---|---:|---:|
| Measurements | 350 | 238 |
| MAE | 118.76 | 117.02 |
| RMSE | 156.51 | 146.87 |
| Mean Bias | 107.12 | -34.66 |

## Key findings
1. Spatial regression improved overall performance compared with basic linear regression.
2. The spatial model achieved an R2 of 0.0254.
3. Suction-side predictions show positive bias.
4. Pressure-side predictions show negative bias.
5. TF220113 suction-side predictions remain particularly challenging.

## Conclusion
The spatial regression model is an improved baseline, but its predictive
performance remains limited. Further nonlinear and physics-informed
modelling is required.
