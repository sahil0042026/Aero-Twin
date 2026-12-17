
"""
AeroTwin - LS-94 Exploratory Data Analysis (EDA)

Loads the processed thermal and aerodynamic datasets,
performs statistical analysis, and saves visualizations.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# 1. PROJECT PATHS
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

DATA_FOLDER = ROOT / "datasets" / "processed"
AERO_FOLDER = DATA_FOLDER / "aerodynamic"

REPORT_FOLDER = ROOT / "reports"
FIGURE_FOLDER = REPORT_FOLDER / "standalone_eda_figures"

FIGURE_FOLDER.mkdir(parents=True, exist_ok=True)


# ============================================================
# 2. LOAD DATASETS
# ============================================================

def load_datasets():

    print("\nLOADING PROCESSED DATASETS")
    print("=" * 55)

    thermal = pd.read_csv(
        DATA_FOLDER / "aerotwin_thermal_dataset.csv"
    )

    operating = pd.read_csv(
        AERO_FOLDER / "aerodynamic_operating_conditions.csv"
    )

    traverse = pd.read_csv(
        AERO_FOLDER / "aerodynamic_traverse_measurements.csv"
    )

    status = pd.read_csv(
        AERO_FOLDER / "aerodynamic_file_status.csv"
    )

    datasets = {
        "Thermal": thermal,
        "Aerodynamic Operating Conditions": operating,
        "Aerodynamic Traverse": traverse,
        "Aerodynamic File Status": status
    }

    for name, df in datasets.items():
        print(f"\n{name}")
        print("Shape:", df.shape)

    return thermal, operating, traverse, status


# ============================================================
# 3. THERMAL DATA ANALYSIS
# ============================================================

def analyze_thermal_data(thermal):

    print("\nTHERMAL DATA ANALYSIS")
    print("=" * 55)

    # Statistical summary
    print("\nStatistical Summary:")

    print(
        thermal[
            ["S_mm", "Tw_in_K", "h_W_m2K"]
        ].describe().T
    )

    # Missing values
    print("\nMissing Values:")

    print(thermal.isnull().sum())

    # Duplicate rows
    print("\nDuplicate Rows:", thermal.duplicated().sum())

    # Blade-side statistics
    print("\nHeat Transfer Statistics by Blade Side:")

    side_statistics = thermal.groupby("Side")[
        "h_W_m2K"
    ].agg([
        "count",
        "mean",
        "median",
        "std",
        "min",
        "max"
    ])

    print(side_statistics)

    # Positive and negative heat-transfer values
    positive_h = thermal.loc[
        thermal["h_W_m2K"] > 0,
        "h_W_m2K"
    ]

    negative_count = (
        thermal["h_W_m2K"] < 0
    ).sum()

    print("\nTotal measurements:", len(thermal))
    print("Positive measurements:", len(positive_h))
    print("Negative measurements:", negative_count)

    # Histogram plots
    columns = [
        ("S_mm", "Surface Location (mm)"),
        ("Tw_in_K", "Initial Wall Temperature (K)"),
        ("h_W_m2K", "Heat Transfer Coefficient (W/m²K)")
    ]

    fig, axes = plt.subplots(1, 3, figsize=(17, 5))

    for ax, (column, label) in zip(axes, columns):

        ax.hist(
            thermal[column].dropna(),
            bins=30,
            edgecolor="black"
        )

        ax.set_title(label)
        ax.set_xlabel(label)
        ax.set_ylabel("Frequency")
        ax.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        FIGURE_FOLDER / "thermal_distributions.png",
        dpi=300
    )

    plt.close()

    # Positive heat-transfer coefficient distribution
    plt.figure(figsize=(9, 5))

    plt.hist(
        positive_h,
        bins=30,
        edgecolor="black"
    )

    plt.title("Distribution of Positive Heat Transfer Coefficients")
    plt.xlabel("Heat Transfer Coefficient (W/m²K)")
    plt.ylabel("Frequency")
    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        FIGURE_FOLDER / "positive_heat_transfer_distribution.png",
        dpi=300
    )

    plt.close()

    # Heat transfer versus blade surface distance
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))

    for ax, side in zip(axes, ["Suction", "Pressure"]):

        side_data = thermal[
            thermal["Side"] == side
        ]

        ax.scatter(
            side_data["S_mm"],
            side_data["h_W_m2K"],
            alpha=0.5,
            s=15
        )

        ax.set_title(f"{side} Side")
        ax.set_xlabel("Surface Distance (mm)")
        ax.set_ylabel("Heat Transfer Coefficient (W/m²K)")
        ax.grid(alpha=0.3)

    plt.suptitle("Heat Transfer Variation Along the Blade Surface")
    plt.tight_layout()

    plt.savefig(
        FIGURE_FOLDER / "heat_transfer_by_blade_side.png",
        dpi=300
    )

    plt.close()

    # Group surface locations into 5 mm intervals
    thermal_binned = thermal.copy()

    thermal_binned["S_bin"] = (
        (thermal_binned["S_mm"] // 5) * 5
    )

    binned_statistics = thermal_binned.groupby(
        ["Side", "S_bin"]
    )["h_W_m2K"].agg(
        ["count", "mean", "median"]
    ).reset_index()

    print("\nBinned Heat Transfer Statistics:")
    print(binned_statistics)

    # Median heat-transfer plot
    plt.figure(figsize=(10, 6))

    for side in ["Suction", "Pressure"]:

        side_data = binned_statistics[
            binned_statistics["Side"] == side
        ]

        plt.plot(
            side_data["S_bin"],
            side_data["median"],
            marker="o",
            linewidth=2,
            label=side
        )

    plt.title("Median Heat Transfer Along Turbine Blade Surface")
    plt.xlabel("Surface Distance (mm)")
    plt.ylabel("Median Heat Transfer Coefficient (W/m²K)")

    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        FIGURE_FOLDER / "median_heat_transfer_by_distance.png",
        dpi=300
    )

    plt.close()

    print("\nThermal analysis completed.")


# ============================================================
# 4. AERODYNAMIC DATA ANALYSIS
# ============================================================

def analyze_aerodynamic_data(operating, traverse, status):

    print("\nAERODYNAMIC DATA ANALYSIS")
    print("=" * 55)

    # Operating-condition statistics
    print("\nOperating Conditions Summary:")

    numeric_columns = [
        "T01_K",
        "P1_Pa",
        "P01_Pa",
        "Tu_percent",
        "M2s",
        "Re2s",
        "Psi_percent",
        "Alpha2_deg"
    ]

    print(operating[numeric_columns].describe().T)

    print("\nOperating Conditions Missing Values:")
    print(operating.isnull().sum())

    # Operating-condition correlation
    correlation = operating[numeric_columns].corr()

    print("\nOperating Conditions Correlation:")
    print(correlation)

    # Traverse statistics
    print("\nTraverse Measurement Summary:")

    print(
        traverse[
            ["X_mm", "P2", "P02", "Yaw"]
        ].describe().T
    )

    print("\nTraverse Missing Values:")
    print(traverse.isnull().sum())

    # Traverse measurements grouped by distance
    traverse_summary = traverse.groupby("X_mm")[
        ["P2", "P02", "Yaw"]
    ].median().reset_index()

    print("\nTraverse Median Summary (first 10 rows):")
    print(traverse_summary.head(10))

    # Plot traverse pressure and angle profiles
    fig, axes = plt.subplots(3, 1, figsize=(10, 12))

    plot_columns = [
        ("P2", "Local Static Pressure"),
        ("P02", "Local Total Pressure"),
        ("Yaw", "Traverse Flow Angle")
    ]

    for ax, (column, label) in zip(axes, plot_columns):

        ax.plot(
            traverse_summary["X_mm"],
            traverse_summary[column],
            marker=".",
            linewidth=1.5
        )

        ax.set_title(label + " Along Traverse Distance")
        ax.set_xlabel("Traverse Distance (mm)")
        ax.set_ylabel(column)
        ax.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        FIGURE_FOLDER / "aerodynamic_traverse_profiles.png",
        dpi=300
    )

    plt.close()

    # File status summary
    print("\nAerodynamic File Status:")

    print("Total files:", len(status))

    print(
        "Files with operating conditions:",
        status["Operating_Conditions"].sum()
    )

    print(
        "Files with traverse headers:",
        status["Traverse_Header"].sum()
    )

    print(
        "Files with no traverse measurements:",
        (status["Traverse_Measurements"] == 0).sum()
    )

    print("\nAerodynamic analysis completed.")


# ============================================================
# 5. MAIN PROGRAM
# ============================================================

def main():

    print("\nAEROTWIN - LS-94 EXPLORATORY DATA ANALYSIS")
    print("=" * 60)

    thermal, operating, traverse, status = load_datasets()

    analyze_thermal_data(thermal)

    analyze_aerodynamic_data(
        operating,
        traverse,
        status
    )

    print("\n" + "=" * 60)
    print("EDA COMPLETED SUCCESSFULLY")
    print("=" * 60)

    print("Generated figures are saved in:")
    print(FIGURE_FOLDER)


if __name__ == "__main__":
    main()
