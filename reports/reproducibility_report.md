# AeroTwin - Dataset Reproducibility Report

## 1. Purpose

This report records the reproducibility verification of the
processed LS-94 thermal and aerodynamic datasets and the
accessibility of the original geometry workbook.

## 2. Processed CSV Verification

| Dataset | Rows | Columns | Duplicate Rows |
|---|---:|---:|---:|
| Thermal | 3612 | 14 | 0 |
| Operating Conditions | 119 | 10 | 0 |
| Traverse Measurements | 210417 | 6 | 0 |
| File Status | 119 | 4 | 0 |

All four processed CSV files were successfully loaded using pandas.

## 3. Preprocessing Reproduction Test

The preprocessing script was executed again:

`python src/preprocessing.py`

The script regenerated the thermal and aerodynamic datasets
from the original LS-94 source files.

The regenerated files were saved in:

`datasets/processed/preprocessing_test/`

The regenerated CSV files were compared with the original
processed CSV files using pandas DataFrame.equals().

| Dataset | Comparison Result |
|---|---|
| Thermal | MATCH |
| Operating Conditions | MATCH |
| Traverse Measurements | MATCH |
| File Status | MATCH |

All four regenerated datasets matched their original
processed counterparts in columns, row order and values.

This confirms that the preprocessing pipeline successfully
reproduced the existing processed datasets.

## 4. Missing Value Verification

| Dataset | Missing Values |
|---|---:|
| Thermal | 390 |
| Operating Conditions | 34 |
| Traverse Measurements | 4 |
| File Status | 0 |

Missing values were retained rather than replaced with
arbitrary values. Previously investigated missing values
were checked against the original source files.

## 5. Source Traceability

| Dataset | Unique Source Files |
|---|---:|
| Thermal | 94 |
| Operating Conditions | 119 |
| Traverse Measurements | 115 |
| File Status | 119 |

Source filenames and source line numbers are retained
where applicable.

## 6. Geometry Workbook Verification

Original workbook:

`datasets/0- geometry/coordinates_LS94.xlsx`

All four sheets were successfully accessed:

| Sheet | Data Shape |
|---|---:|
| PROFILE COORDINATES STAGGERED | 403 x 4 |
| COOLING SYSTEM COORDINATES STAG | 10 x 4 |
| PROFILE COORDINATES X-Y | 403 x 4 |
| COOLING SYSTEM COORDINATES X-Y | 10 x 4 |

The workbook exists at the expected location and all
four sheets are accessible.

## 7. EDA Execution Verification

The EDA script was executed successfully:

`python src/eda.py`

The script loaded the processed thermal and aerodynamic
datasets and completed the exploratory data analysis.

Five EDA figures were successfully generated:

1. aerodynamic_traverse_profiles.png
2. heat_transfer_by_blade_side.png
3. median_heat_transfer_by_distance.png
4. positive_heat_transfer_distribution.png
5. thermal_distributions.png

The figures were saved in:

`reports/standalone_eda_figures/`

## 8. Conclusion

The preprocessing script was successfully rerun, and all
four regenerated CSV datasets matched the original
processed datasets.

The dataset loading checks, source traceability checks,
geometry workbook inspection and EDA execution were
successfully completed.

Missing values were preserved rather than replaced with
arbitrary values.

These results provide evidence that the dataset
preprocessing and EDA workflow can be reproduced using
the available LS-94 source data and project scripts.
