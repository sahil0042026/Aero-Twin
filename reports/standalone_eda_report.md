# AeroTwin - Standalone Exploratory Data Analysis Report

## 1. Objective

The purpose of this analysis is to perform exploratory data analysis on the processed LS-94 turbine cascade thermal and aerodynamic datasets using Python.

The analysis uses Pandas for data analysis and Matplotlib for visualization.

## 2. Datasets Analysed

| Dataset | Rows | Columns |
|---|---:|---:|
| Thermal dataset | 3,612 | 14 |
| Aerodynamic operating conditions | 119 | 10 |
| Aerodynamic traverse measurements | 210,417 | 6 |
| Aerodynamic file status | 119 | 4 |

## 3. Thermal Data Analysis

- Total measurements: 3,612.
- Pressure-side measurements: 1,430.
- Suction-side measurements: 2,182.
- Duplicate rows: 0.
- Missing P1_Pa values: 390.
- Positive heat-transfer measurements: 3,608.
- Negative heat-transfer measurements: 4.

### Heat Transfer Statistics

| Blade Side | Mean h (W/m2K) | Median h (W/m2K) |
|---|---:|---:|
| Pressure | 580.36 | 552.105 |
| Suction | 707.65 | 716.770 |

The negative heat-transfer values were retained for investigation rather than automatically removed.

## 4. Aerodynamic Data Analysis

### Operating Conditions

- Total operating-condition records: 119.
- Missing P1_Pa values: 32.
- Missing Psi_percent values: 1.
- Missing Alpha2_deg values: 1.
- Duplicate rows: 0.

The turbulence intensity column (Tu_percent) has a constant value of 0.9 in all records. Therefore, its correlation with other variables is undefined.

### Traverse Measurements

- Total traverse measurements: 210,417.
- Unique source files: 115.
- Missing P02 values: 2.
- Missing Yaw values: 2.
- Duplicate rows: 0.

The missing traverse values were retained and documented.

## 5. Generated Visualizations

Five plots were successfully generated:

1. thermal_distributions.png
2. positive_heat_transfer_distribution.png
3. heat_transfer_by_blade_side.png
4. median_heat_transfer_by_distance.png
5. aerodynamic_traverse_profiles.png

All figures are saved in:

`reports/standalone_eda_figures/`

## 6. Tools and Libraries

- Python
- Pandas
- Matplotlib
- pathlib

## 7. Execution

The standalone EDA script is located at:

`src/eda.py`

To execute the analysis:

```powershell
python .\src\eda.py
```

## 8. Conclusion

The standalone EDA script successfully loaded and analysed all four processed datasets.

Statistical summaries, missing-value checks, duplicate checks, blade-side comparisons, and aerodynamic traverse visualizations were generated successfully.

The analysis provides a foundation for subsequent data modelling and physics-informed neural network development.

**Status:** Standalone EDA execution and visualization generation successful.
