
# AeroTwin – Dataset Reproducibility Report

## 1. Purpose

This report records the verification of the processed LS-94
datasets and the accessibility of the original geometry workbook.

## 2. Processed CSV Verification

| Dataset | Rows | Columns | Duplicate Rows |
|---|---:|---:|---:|
| Thermal | 3612 | 14 | 0 |
| Operating Conditions | 119 | 10 | 0 |
| Traverse Measurements | 210417 | 6 | 0 |
| File Status | 119 | 4 | 0 |

All four CSV files were successfully reloaded using pandas.

## 3. Missing Value Verification

| Dataset | Missing Values |
|---|---:|
| Thermal | 390 |
| Operating Conditions | 34 |
| Traverse Measurements | 4 |
| File Status | 0 |

Missing values were retained rather than replaced with
arbitrary values. Previously investigated missing values
were confirmed against the original source files.

## 4. Source Traceability

| Dataset | Unique Source Files |
|---|---:|
| Thermal | 94 |
| Operating Conditions | 119 |
| Traverse Measurements | 115 |
| File Status | 119 |

Source filenames and source line numbers are retained
where applicable.

## 5. Geometry Workbook Verification

Original workbook:
datasets/0- geometry/coordinates_LS94.xlsx

All four sheets were successfully read:

| Sheet | Data Shape |
|---|---:|
| PROFILE COORDINATES STAGGERED | 403 x 4 |
| COOLING SYSTEM COORDINATES STAG | 10 x 4 |
| PROFILE COORDINATES X-Y | 403 x 4 |
| COOLING SYSTEM COORDINATES X-Y | 10 x 4 |

The workbook exists at the expected location and all
four sheets are accessible.

## 6. Conclusion

All four processed CSV datasets were successfully reloaded.
Their expected shapes and columns were verified, and no
duplicate complete rows were detected.

The original geometry workbook and all four of its sheets
were also successfully accessed.

Missing values were preserved as part of the original data.
These checks support reproducibility of dataset loading
and accessibility. They do not independently prove that
the original extraction process can be reproduced from
scratch.
