# AeroTwin – LS-94 Dataset EDA Report

## 1. Dataset Overview

- Dataset: LS-94 turbine cascade experimental dataset
- Data type: Thermal measurements
- Experimental files: 94
- Total measurement records: 3,612
- Columns: 14
- Blade sides: Pressure and Suction

## 2. Dataset Distribution

- Pressure-side records: 1,430
- Suction-side records: 2,182
- Every experimental file contains measurements on both sides.

## 3. Data Quality Findings

- Exact duplicate measurement rows: 0
- Missing P1 values: 390 records across 13 files.
- These missing P1 values were verified in the original TXT files.
- Four negative heat-transfer coefficient records were identified.
- Negative values were retained for investigation.
- An unusually high Reynolds number of 505,390,628
  was identified in TF150113.001.txt and verified
  against the original source.

## 4. Measurement Locations

Two measurement configurations were identified.

Configuration A:
- Pressure side: 11 positions
- Suction side: 19 positions
- Number of files: 28

Configuration B:
- Pressure side: 17 positions
- Suction side: 25 positions
- Number of files: 66

All measurement positions in Configuration A are shared
with Configuration B. Configuration B has six additional
positions on each side.

## 5. Operating Conditions

The thermal measurements were merged with their
corresponding experimental operating conditions using
Source_File as the unique matching key.

Important variables include:
- T01_K: Inlet total temperature
- P1_Pa: Inlet static pressure
- P01_Pa: Inlet total pressure
- Tu_percent: Inlet turbulence intensity
- M2s: Exit isentropic Mach number
- Re2s: Exit isentropic Reynolds number
- Tw_av_initial_K: Average initial wall temperature

Tu_percent is constant in this dataset and has no
variation across the experimental files.

## 6. Data Preparation

- Preserved original measurement values.
- Retained missing P1 values as NaN.
- Retained negative heat-transfer values for investigation.
- Preserved source file names and source line numbers.
- Exported the merged dataset as a CSV file.

## 7. Processed Dataset

File: datasets/processed/aerotwin_thermal_dataset.csv

Shape: 3,612 rows × 14 columns

## 8. Conclusion

The LS-94 thermal dataset has been inspected, validated,
and prepared for subsequent AeroTwin modelling work.

Further investigation of unusual measurements and
physical boundary conditions is required before PINN
training.