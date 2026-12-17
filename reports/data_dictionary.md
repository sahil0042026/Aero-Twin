
# AeroTwin – LS-94 Dataset Data Dictionary

## 1. Thermal Dataset

File: datasets/processed/aerotwin_thermal_dataset.csv

| Column | Description | Unit |
|---|---|---|
| Test | Experimental test identifier | — |
| Source_File | Original source filename | — |
| Source_Line | Line number in original source file | — |
| Side | Blade surface: Suction or Pressure | — |
| S_mm | Curvilinear distance along blade surface | mm |
| Tw_in_K | Initial wall temperature | K |
| h_W_m2K | Forced convection heat-transfer coefficient | W/(m²·K) |
| T01_K | Inlet total temperature | K |
| P1_Pa | Inlet static pressure | Pa |
| P01_Pa | Inlet total pressure | Pa |
| Tu_percent | Turbulence intensity | % |
| M2s | Isentropic exit Mach number | — |
| Re2s | Isentropic exit Reynolds number | — |
| Tw_av_initial_K | Average initial wall temperature | K |

## 2. Geometry Dataset

Original file: datasets/0- geometry/coordinates_LS94.xlsx

The workbook contains four sheets:

- PROFILE COORDINATES STAGGERED
- COOLING SYSTEM COORDINATES STAG
- PROFILE COORDINATES X-Y
- COOLING SYSTEM COORDINATES X-Y

| Column | Description | Unit |
|---|---|---|
| X | X coordinate of a geometry point | Not confirmed |
| Y | Y coordinate of a geometry point | Not confirmed |
| Z | Z coordinate of a geometry point | Not confirmed |

The profile sheets contain 403 coordinate points each.
The cooling-system sheets contain 11 rows each, including
coordinate and reference information.

The two profile representations should be kept distinct.
Do not assume a coordinate transformation or physical unit
without checking the original geometry documentation.

## 3. Aerodynamic Operating Conditions

File: datasets/processed/aerodynamic/aerodynamic_operating_conditions.csv

| Column | Description | Unit |
|---|---|---|
| Test | Experimental test identifier | — |
| T01_K | Inlet total temperature | K |
| P1_Pa | Inlet static pressure | Pa |
| P01_Pa | Inlet total pressure | Pa |
| Tu_percent | Turbulence intensity | % |
| M2s | Isentropic exit Mach number | — |
| Re2s | Isentropic exit Reynolds number | — |
| Psi_percent | Psi parameter from source dataset | % |
| Alpha2_deg | Blade-to-blade flow angle | degrees |
| Source_File | Original source filename | — |

## 4. Aerodynamic Traverse Measurements

File: datasets/processed/aerodynamic/aerodynamic_traverse_measurements.csv

| Column | Description | Unit |
|---|---|---|
| Source_File | Original source filename | — |
| Source_Line | Original text-file line number | — |
| X_mm | Distance from Tap #4 along the probe traverse | mm |
| P2 | Local static pressure | Not confirmed |
| P02 | Local total pressure | Not confirmed |
| Yaw | Traverse flow-angle measurement | Not confirmed |

The source documentation identifies P2 as local static pressure,
P02 as local total pressure and describes the flow-angle
measurement as alpha2. The traverse header uses the name Yaw.
The exact units and equivalence of the angle labels should be
confirmed before renaming or converting these variables.

## 5. Aerodynamic File Status

File: datasets/processed/aerodynamic/aerodynamic_file_status.csv

| Column | Description |
|---|---|
| Filename | Original aerodynamic text filename |
| Operating_Conditions | Whether operating conditions were extracted |
| Traverse_Header | Whether a traverse header was found |
| Traverse_Measurements | Number of extracted traverse records |

## 6. Data Quality and Traceability

- Original source filenames are retained for traceability.
- Source line numbers are retained for extracted measurements.
- Missing values present in the original files are preserved.
- Potential statistical outliers are retained unless independently
  confirmed as errors.
- Units that could not be confirmed are explicitly marked
  as not confirmed.

## 7. Intended Use

The processed datasets support the AeroTwin project:

- Thermal measurements: heat-transfer and wall-temperature analysis.
- Geometry coordinates: blade-profile and cooling-system geometry.
- Aerodynamic operating conditions: experimental operating parameters.
- Aerodynamic traverse measurements: pressure and flow-angle analysis.

These datasets can be used as inputs for subsequent modelling
and integration after the modelling team confirms the required
variables, units, coordinate conventions and boundary conditions.
