
# AeroTwin - LS-94 Geometry Analysis Report

## 1. Dataset Information

- Source file: coordinates_LS94.xlsx
- Geometry configuration: X-Y
- Total profile points: 403
- Z coordinate: 0 for all inspected points

## 2. Geometry Inspection

- Minimum X: 0.000000
- Maximum X: 67.800023
- Minimum Y: 0.000000
- Maximum Y: 18.687561

The profile contains two main geometric branches connected
around the leading-edge and trailing-edge regions.

## 3. Geometry Length Analysis

| Region | Length (coordinate units) |
|---|---:|
| Upper geometric surface | 76.605836 |
| Lower geometric surface | 73.077126 |
| Trailing-edge transition (Point 205 to 211) | 1.196341 |
| First-to-last point gap | 0.931555 |
| Original open-contour length | 150.879303 |
| Estimated closed-contour length | 151.810858 |

Note: The lower geometric surface length excludes the
straight-line gap between the final and first points.
The closed-contour estimate includes that gap.

## 4. Geometry Configuration Comparison

The X-Y and staggered configurations were compared.

- Both configurations contain 403 points.
- Corresponding segment lengths match.
- Total contour lengths match.
- A rigid rotation and translation align the two configurations.

## 5. Thermal Dataset Connection

The thermal dataset contains 3612 measurements.

- Suction-side measurements: 2182
- Pressure-side measurements: 1430

The LS-94 README describes S as the curvilinear abscissa
of the sensor location on the suction and pressure sides.

The exact coordinate units, surface origins, and mapping
between thermal S positions and geometry points have not
yet been established.

## 6. Limitations and Precautions

1. Geometry coordinate units are not confirmed by the README.
2. Official suction-side and pressure-side branch identification
   remains to be verified.
3. Thermal S positions must not be directly equated with
   geometry cumulative distance without a verified mapping.
4. All original geometry points have been preserved.
5. The original Excel dataset has not been modified.

## 7. Conclusion

The LS-94 blade geometry has been inspected, plotted,
and compared across both coordinate configurations.

The geometry is ready for the next stage of data preparation,
subject to verification of surface orientation and measurement
coordinate mapping.
