
# Unmatched Thermal File Investigation

## Reynolds Number Anomaly: TF150113.001

During the investigation of 21 thermal files missing from all six
test-list workbook sheets, an unusual Reynolds number was identified.

| Measurement | Value |
|---|---:|
| Source file | TF150113.001.txt |
| Mach number (M2s) | 0.123 |
| Reynolds number (Re2s) | 505390628 |
| Median Re2s of other 10 TF150113 files | 1596264.5 |
| Deviation factor | 316.61 times |

The original text file was inspected. The unusual values are present
in the original source and were not introduced by the extraction code.

The physical correctness of these values has not yet been established.
The record is retained and flagged for further investigation rather
than deleted or modified.

## Current conclusion

This is a source-data anomaly requiring verification before model
training. It should not be silently corrected or removed.


## Classification Investigation of 21 Unmatched Files

A total of 21 source files were absent from all six
test-list workbook sheets.

### Classification summary

| Evidence | Number of files | Interpretation |
|---|---:|---|
| Cooling section present | 8 | Likely Thermal_SS (inferred) |
| Cooling section not found | 13 | Unknown |
| Total | 21 | Investigated |

The eight files containing cooling sections have cooling
parameter values consistent with the known Thermal_SS
experiments. This classification is tentative, not confirmed.

The remaining 13 files have no cooling section identified
in the inspected source files. Their thermal categories
remain unknown.

No original records have been deleted or relabelled.

### Data-quality observation

TF150113.001 contains a Reynolds number of 505390628,
which is 316.61 times the median of the other ten
TF150113 files. The original source record was verified.
The observation is retained and flagged for investigation.


## Cooling Evidence Check for 13 Unclassified Files

All 13 unclassified files were inspected for four cooling-related
indicators:

| Indicator | Files containing indicator |
|---|---:|
| T0c (coolant temperature) | 0 |
| m_c (coolant mass flow) | 0 |
| BR (blowing ratio) | 0 |
| Cooling section (Blade and Pinf) | 0 |

No cooling-related indicators were found in these 13 files.

This finding is consistent with the possibility that these are
non-injection experiments. However, their classification as
Thermal_no_inj remains unconfirmed because they are absent from
all six test-list workbook sheets.

The files remain classified as Unknown pending further verification.


## Final Classification Evidence – 21 Unmatched Files

### Classification summary

A total of 21 thermal source files were absent from all six
sheets of the original `tests_list.xls` workbook.

The original source files were inspected for:
- Coolant temperature marker (`T0c`)
- Coolant mass-flow marker (`m_c`)
- Blowing ratio (`BR`)
- Cooling pressure marker (`Pinf`)
- Presence of the cooling section

### Confirmed-category validation

The cooling-section detection method was tested against all
73 experiments listed in the three confirmed thermal sheets.

| Workbook category | Files checked | Cooling sections found |
|---|---:|---:|
| Thermal_no_inj | 13 | 0 |
| Thermal_SS | 29 | 29 |
| Thermal_PS | 31 | 29 |

Two confirmed Thermal_PS files, TF240113.001.txt and
TF250113.006.txt, had no cooling-section markers.

This demonstrates that absence of cooling markers alone
cannot prove that an experiment was non-injected.

### Inferred classification of unmatched files

Eight unmatched files contained cooling sections and had
measured cooling parameters:

- Blowing ratio (BR): 0.344–0.677
- Momentum ratio (I): 0.276
- Discharge coefficient (Cd): 0.546–0.644

Their cooling parameters broadly matched the confirmed
Thermal_SS experimental ranges and were inconsistent with
the observed Thermal_PS parameter ranges.

These eight files were provisionally classified as
"Likely Thermal_SS (inferred)" with moderate confidence.

The remaining 13 files had no detected cooling-section
markers or extracted cooling parameters. They were retained
as "Unknown" because absence of these markers does not
establish a confirmed no-injection condition.

### Final classification

| Suggested category | Number of files |
|---|---:|
| Likely Thermal_SS (inferred) | 8 |
| Unknown | 13 |
| Total | 21 |

### Data integrity and limitations

- No original source files were modified.
- No original dataset labels were overwritten.
- Inferred categories are not treated as confirmed labels.
- The operating conditions were retained for further analysis.
- TF150113.001.txt remains flagged for its unusually high
  Reynolds number and unusually low Mach number.

The detailed evidence table is saved separately at:

`reports/unmatched_file_classification.csv`

This investigation provides a reproducible record of the
unmatched-file analysis while preserving uncertainty where
the original workbook does not provide confirmation.
