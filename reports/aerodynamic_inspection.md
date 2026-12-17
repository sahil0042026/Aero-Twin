
# LS-94 Aerodynamic Dataset Inspection Report

## 1. Dataset Overview

The LS-94 aerodynamic dataset contains 119 text files.
The files were inspected to identify operating conditions,
blade cooling conditions and aerodynamic traverse measurements.

### Extracted datasets

| Dataset | Records | Columns |
|---|---:|---:|
| Operating conditions | 119 | 10 |
| Traverse measurements | 210,417 | 6 |
| File status | 119 | 4 |

## 2. Operating Conditions

The operating-condition dataset contains 119 experimental tests.

Extracted variables:
- Test
- T01_K
- P1_Pa
- P01_Pa
- Tu_percent
- M2s
- Re2s
- Psi_percent
- Alpha2_deg
- Source_File

### Validation

- Total records: 119
- Unique source files: 119
- Duplicate rows: 0
- Missing P1 values: 32
- Missing Psi values: 1
- Missing Alpha2 values: 1

The missing values were checked against the original text files.
They were already absent in the source data and were not created
by the extraction process.

## 3. Traverse Measurements

The traverse dataset contains 210,417 measurements extracted
from 115 files.

Variables:
- Source_File
- Source_Line
- X_mm
- P2
- P02
- Yaw

### Validation

- Total measurements: 210,417
- Files containing traverse measurements: 115
- Unique X positions: 253
- Missing X values: 0
- Missing P2 values: 0
- Missing P02 values: 2
- Missing Yaw values: 2
- Duplicate complete rows: 0
- Duplicate source-file and source-line combinations: 0

The two missing P02 and Yaw values occur in
CC110912out.011.txt and were confirmed in the original file.

The P2 and P02 pressure units and the Yaw angle units
were not confirmed from the available documentation.
Therefore, the exported column names do not assume units.

## 4. File Structure and Extraction Status

A total of 119 aerodynamic files were inspected.

- Operating-condition records were found in all 119 files.
- Traverse measurements were extracted from 115 files.
- Four files had no traverse header and no traverse measurements.
- Cooling-condition headers were found in 65 files.
- Fifty-four files did not contain a cooling-condition header.

The four files without traverse measurements were:

- cc110912out.001.txt
- cc280812out.001.txt
- cc280812out.002.txt
- cc280812out.003.txt

These files were retained in the file-status record.
They were not automatically classified as corrupted.

## 5. Statistical Inspection

### Operating conditions

- T01 range: 327.9 K to 396.8 K
- M2s range: 0.693 to 1.218
- Re2s range: 471,438 to 1,555,256
- Tu was 0.9% across all 119 records.

### Traverse measurements

- X range: 0.05 mm to 2.57 mm
- P2 range: 25,129 to 157,124 (unit not confirmed)
- P02 range: 51,909 to 211,889 (unit not confirmed)
- Yaw range: 67.46 to 78.96 (unit not confirmed)

## 6. Potential Outliers

IQR-based inspection identified potential statistical outliers
in T01, Psi, Alpha2 and Yaw.

These values were checked against the original source files.
The inspected examples were present in the original data.

Some Yaw values flagged by the IQR method formed continuous
measurement patterns rather than isolated abnormal points.

Therefore, potential outliers were retained and documented.
They were not removed solely because of statistical thresholds.

## 7. Data Quality Decisions

1. Missing values from the original files were retained.
2. No measurement rows were removed solely because of
   statistical outlier detection.
3. Source filenames and line numbers were retained for traceability.
4. Four files without traverse measurements were recorded
   in the file-status dataset.
5. P2, P02 and Yaw were given unit-neutral column names
   because their units were not confirmed.

## 8. Exported Files

The processed aerodynamic datasets are stored in:

`datasets/processed/aerodynamic/`

- aerodynamic_operating_conditions.csv
- aerodynamic_traverse_measurements.csv
- aerodynamic_file_status.csv

## 9. Conclusion

The LS-94 aerodynamic files were inspected, parsed and validated.
Operating conditions were extracted for all 119 files, while
210,417 traverse measurements were extracted from 115 files.

Missing values, file structure differences and potential outliers
were investigated. The original measurements were preserved,
and the processed datasets were exported for subsequent modelling
and integration.
