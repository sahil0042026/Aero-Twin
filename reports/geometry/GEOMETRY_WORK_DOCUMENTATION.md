# AeroTwin Project – LS-94 Geometry Analysis Documentation

## 1. Introduction

As part of the AeroTwin project, geometry analysis was performed using the LS-94 turbine blade geometry dataset.

The objective of this stage was to understand the turbine blade profile, inspect its coordinate configurations, calculate geometric distances, visualize important regions and investigate how the geometry could eventually be connected to the thermal experimental measurements.

The analysis was performed using Python, Pandas, NumPy and Matplotlib in a Jupyter Notebook.

## 2. Dataset Information

**Source file:** `coordinates_LS94.xlsx`

**Location:** `datasets/0- geometry/`

The Excel workbook contains two geometry representations:

1. PROFILE COORDINATES X-Y
2. PROFILE COORDINATES STAGGERED

Both configurations contain 403 coordinate points, with X, Y and Z coordinates.

The X-Y configuration was selected as the primary representation for visual analysis because its orientation makes the blade profile easier to inspect.

## 3. Development Environment and Libraries

The following Python libraries were used:

| Library | Purpose |
|---|---|
| Pandas | Reading and processing Excel and CSV data |
| NumPy | Numerical calculations and coordinate analysis |
| Matplotlib | Plotting and visualizing blade geometry |
| pathlib | Managing project paths and saving outputs |

A separate notebook was created:

`notebooks/02_geometry_analysis.ipynb`

The notebook uses the project directory to access the original geometry workbook and save the generated results.

## 4. Geometry Data Loading and Inspection

The X-Y geometry sheet was loaded into a Pandas DataFrame.

The following activities were performed:

- Loaded the geometry coordinates from Excel.
- Assigned appropriate column names.
- Converted coordinate columns into numeric values.
- Checked missing values.
- Inspected the number of coordinate points.
- Examined minimum and maximum coordinate values.

**Results:**

- Total geometry points: 403
- Missing coordinate values: None
- All Z coordinates: 0

The geometry represents a two-dimensional blade profile.

## 5. Blade Profile Visualization

The X-Y coordinates were plotted using Matplotlib.

The visualization helped identify:

- Overall turbine blade shape.
- Upper and lower curved regions.
- Leading-edge region.
- Trailing-edge region.

Important coordinate locations were also identified.

| Feature | Point number |
|---|---:|
| Minimum X | 26 |
| Maximum X | 205 |
| Maximum Y | 105 |
| Minimum Y | 211 |

These points were marked on the geometry plot to understand the profile shape and coordinate ordering.

## 6. Point Ordering Analysis

The order of the 403 coordinate points was inspected.

The purpose was to understand how the geometry coordinates follow the blade contour.

A separate plot was generated to visualize the point ordering.

This helped identify the progression of coordinates around the blade profile.

All original geometry points were preserved.

## 7. Segment Distance Calculation

The distance between consecutive geometry points was calculated using the Euclidean distance formula.

\[
d_i = \sqrt{(X_i-X_{i-1})^2+(Y_i-Y_{i-1})^2}
\]

The calculations were performed using NumPy.

The first point was assigned a segment distance of zero because it has no preceding point.

**Results:**

| Statistic | Value |
|---|---:|
| Number of points | 403 |
| Minimum segment distance | 0.128390 |
| Median segment distance | 0.296340 |
| Mean segment distance | 0.375322 |
| Maximum segment distance | 1.564973 |

The distribution of segment distances was plotted and saved.

Larger distances were inspected individually to understand variations in geometry sampling density.

No geometry points were removed.

## 8. Cumulative Distance Calculation

Cumulative distance was calculated by adding the distances between consecutive points.

\[
S_i = \sum_{j=2}^{i}d_j
\]

This calculation provides the distance travelled along the ordered geometry coordinates.

**Result:**

Original open-contour length:

150.879303 coordinate units.

The calculated cumulative distance was added to the geometry DataFrame.

A new CSV file was generated:

`reports/geometry/ls94_geometry_with_distances.csv`

The CSV contains:

- Point
- X
- Y
- Z
- Segment_Distance
- Cumulative_Distance

The original Excel workbook was not modified.

## 9. Comparison of X-Y and Staggered Configurations

The second geometry representation, PROFILE COORDINATES STAGGERED, was also loaded and inspected.

Both configurations were plotted side by side.

The following comparisons were performed:

- Number of points.
- Total contour length.
- Individual segment lengths.
- Corresponding coordinate ordering.

**Results:**

| Comparison | Result |
|---|---|
| X-Y points | 403 |
| Staggered points | 403 |
| X-Y contour length | 150.879303 |
| Staggered contour length | 150.879303 |
| Maximum segment-length difference | 0 |
| Mean segment-length difference | 0 |
| Matching segment lengths | 403 out of 403 |

A rigid alignment calculation using Singular Value Decomposition (SVD) was also performed.

The transformation involved rotation and translation.

The maximum alignment error was zero at the reported precision.

This confirms that the two configurations represent the same ordered contour in different coordinate arrangements.

## 10. Important Geometry Reference Points

Four important coordinate locations were inspected and marked.

| Point | X coordinate | Y coordinate |
|---|---:|---:|
| 26 | 0.000000 | 9.087238 |
| 105 | 11.836043 | 18.687561 |
| 205 | 67.800023 | 0.698691 |
| 211 | 66.981185 | 0.000000 |

These locations helped us understand the blade profile and identify regions requiring further investigation.

The complete profile was subsequently divided into provisional upper and lower geometric branches for visualization.

The official suction-side and pressure-side identification has not yet been verified.

## 11. Trailing-Edge Region Inspection

The region around geometry points 200–215 was inspected separately.

This region was plotted at a larger scale to understand the transition between the two geometric branches.

Points 205 to 211 were selected for a focused transition-length calculation.

**Results:**

- Starting point: 205
- Ending point: 211
- Total points inspected: 7
- Transition length: 1.196341 coordinate units

The points form a curved transition in the plotted geometry.

All points were preserved.

## 12. Final Geometry Length Analysis

The geometry was divided into provisional geometric sections for length analysis.

The straight-line gap between the last and first geometry points was calculated separately.

**Final results:**

| Measurement | Length (coordinate units) |
|---|---:|
| Upper geometric surface | 76.605836 |
| Lower geometric surface | 73.077126 |
| Trailing-edge transition | 1.196341 |
| First-to-last point gap | 0.931555 |
| Original open-contour length | 150.879303 |
| Estimated closed-contour length | 151.810858 |

The closed-contour estimate includes the straight-line gap between the final and first coordinate points.

The coordinate units have not been confirmed from the available README documentation. Therefore, these values are reported as coordinate units rather than millimetres.

## 13. Connection with the Thermal Dataset

The thermal dataset was also inspected to understand the relationship between geometry and experimental measurements.

**Thermal dataset:** `datasets/processed/aerotwin_thermal_dataset.csv`

Total measurements: 3,612.

| Surface | Measurements |
|---|---:|
| Suction side | 2,182 |
| Pressure side | 1,430 |

The thermal dataset contains a measurement-position column named `S_mm`.

The LS-94 README explains that S represents the curvilinear abscissa of the sensor location for both suction and pressure sides.

It also explains:

- `Twin`: Local initial wall temperature before the test starts.
- `h`: Local forced convection heat-transfer coefficient.

The measurement positions were inspected separately for both surfaces.

However, the exact geometry coordinate units, measurement reference origins and mapping between the thermal measurement positions and geometry points have not yet been established.

Therefore, direct mapping between geometry cumulative distance and thermal S positions has not been assumed.

## 14. Generated Outputs

### Notebook

`notebooks/02_geometry_analysis.ipynb`

Contains the geometry inspection, calculations, visualizations and comparisons.

### Processed geometry data

`reports/geometry/ls94_geometry_with_distances.csv`

Contains the geometry coordinates with segment and cumulative distances.

### Final report

`reports/geometry/geometry_analysis_final.md`

Contains the final geometry findings and calculated measurements.

### Generated figures

The following figures were saved in `reports/geometry/figures/`:

1. `ls94_blade_profile.png`
2. `ls94_point_ordering.png`
3. `ls94_segment_distance_distribution.png`
4. `ls94_geometry_configuration_comparison.png`
5. `ls94_important_reference_points.png`
6. `ls94_upper_lower_branches.png`
7. `ls94_complete_blade_surfaces.png`
8. `ls94_trailing_edge_inspection.png`

The final file verification confirmed that all ten checked geometry outputs, including the report and processed CSV, were present.

## 15. Limitations and Further Considerations

The following points must be addressed before using the geometry directly in the PINN model:

1. The geometry coordinate units must be confirmed.
2. The official suction-side and pressure-side geometry branches must be identified.
3. The reference origins and direction of thermal S measurements must be established.
4. Thermal measurement positions must be mapped correctly to the geometry.
5. Appropriate physical boundary conditions must be defined before model development.

No unsupported geometry-to-thermal mapping has been introduced.

## 16. Conclusion

The LS-94 turbine blade geometry analysis was completed using Python.

The work included geometry loading, coordinate inspection, profile visualization, point-ordering analysis, segment-distance calculation, cumulative-distance calculation, comparison of two geometry configurations, reference-point identification and trailing-edge inspection.

The X-Y and staggered geometry configurations were verified to have matching segment lengths and contour lengths.

A processed geometry CSV, multiple figures and a final geometry report were generated successfully.

The geometry analysis provides a foundation for the next stage of AeroTwin: preparing the experimental data and geometry for physics-informed thermal modelling.

**Status: Geometry inspection and preliminary geometric analysis completed.**