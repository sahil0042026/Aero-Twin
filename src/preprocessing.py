
"""
AeroTwin - LS-94 Dataset Preprocessing

Extracts thermal and aerodynamic measurements from
the original LS-94 experimental text files.

Test outputs are saved separately so existing processed
datasets are not overwritten.
"""

from pathlib import Path
import pandas as pd


# ============================================================
# 1. PROJECT FOLDERS
# ============================================================

REPO_ROOT = Path(__file__).resolve().parents[1]

SOURCE_ROOT = REPO_ROOT

THERMAL_FOLDER = SOURCE_ROOT / "datasets" / "2- heat transfer"
AERO_FOLDER = SOURCE_ROOT / "datasets" / "1- aerodynamics"

OUTPUT_FOLDER = SOURCE_ROOT / "datasets" / "processed" / "preprocessing_test"
AERO_OUTPUT_FOLDER = OUTPUT_FOLDER / "aerodynamic"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
AERO_OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)


# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

def to_number(value):
    """Convert a value to a number; invalid values become NaN."""
    return pd.to_numeric(str(value).strip(), errors="coerce")


def read_text_file(file_path):
    """Read a text file while handling encoding errors."""
    return file_path.read_text(
        encoding="utf-8",
        errors="replace"
    ).splitlines()


# ============================================================
# 3. THERMAL DATA PREPROCESSING
# ============================================================

def process_thermal_data():

    print("\n" + "=" * 60)
    print("THERMAL DATA PREPROCESSING")
    print("=" * 60)

    if not THERMAL_FOLDER.exists():
        raise FileNotFoundError(
            f"Thermal folder not found: {THERMAL_FOLDER}"
        )

    thermal_files = sorted(THERMAL_FOLDER.rglob("*.txt"))

    print("Thermal files found:", len(thermal_files))

    thermal_records = []
    operating_conditions = []

    for file_path in thermal_files:

        lines = read_text_file(file_path)

        if len(lines) < 13:
            print("Skipping incomplete file:", file_path.name)
            continue

        # Extract operating conditions from line 2.
        values = [
            value.strip()
            for value in lines[1].rstrip().split("\t")
        ]

        def get_value(index):
            if index < len(values):
                return to_number(values[index])
            return float("nan")

        test_id = file_path.stem.split(".")[0]

        operating_conditions.append({
            "Source_File": file_path.name,
            "Test": values[0] if values else test_id,
            "T01_K": get_value(1),
            "P1_Pa": get_value(2),
            "P01_Pa": get_value(3),
            "Tu_percent": get_value(4),
            "M2s": get_value(5),
            "Re2s": get_value(6),
            "Tw_av_initial_K": get_value(7)
        })

        # Measurements begin at line 13.
        for line_number, line in enumerate(lines[12:], start=13):

            row = line.rstrip("\r\n").split("\t")

            # Suction-side measurement.
            if len(row) >= 3 and row[0].strip():

                thermal_records.append({
                    "Test": test_id,
                    "Source_File": file_path.name,
                    "Source_Line": line_number,
                    "Side": "Suction",
                    "S_mm": to_number(row[0]),
                    "Tw_in_K": to_number(row[1]),
                    "h_W_m2K": to_number(row[2])
                })

            # Pressure-side measurement.
            if len(row) >= 7 and row[4].strip():

                thermal_records.append({
                    "Test": test_id,
                    "Source_File": file_path.name,
                    "Source_Line": line_number,
                    "Side": "Pressure",
                    "S_mm": to_number(row[4]),
                    "Tw_in_K": to_number(row[5]),
                    "h_W_m2K": to_number(row[6])
                })

    measurements_df = pd.DataFrame(thermal_records)
    conditions_df = pd.DataFrame(operating_conditions)

    # Merge measurements with operating conditions.
    thermal_df = pd.merge(
        measurements_df,
        conditions_df,
        on="Source_File",
        how="left",
        validate="many_to_one",
        suffixes=("", "_operating")
    )

    if "Test_operating" in thermal_df.columns:
        thermal_df = thermal_df.drop(columns=["Test_operating"])

    thermal_columns = [
        "Test",
        "Source_File",
        "Source_Line",
        "Side",
        "S_mm",
        "Tw_in_K",
        "h_W_m2K",
        "T01_K",
        "P1_Pa",
        "P01_Pa",
        "Tu_percent",
        "M2s",
        "Re2s",
        "Tw_av_initial_K"
    ]

    thermal_df = thermal_df[thermal_columns]

    # Save test output separately.
    output_file = OUTPUT_FOLDER / "aerotwin_thermal_dataset.csv"
    thermal_df.to_csv(output_file, index=False)

    print("\nThermal preprocessing completed.")
    print("Files processed:", len(thermal_files))
    print("Dataset shape:", thermal_df.shape)
    print("Unique source files:", thermal_df["Source_File"].nunique())
    print("\nMeasurements by side:")
    print(thermal_df["Side"].value_counts())
    print("\nMissing values:")
    print(thermal_df.isnull().sum())
    print("\nSaved:", output_file)

    return thermal_df


# ============================================================
# 4. AERODYNAMIC DATA PREPROCESSING
# ============================================================

def process_aerodynamic_data():

    print("\n" + "=" * 60)
    print("AERODYNAMIC DATA PREPROCESSING")
    print("=" * 60)

    if not AERO_FOLDER.exists():
        raise FileNotFoundError(
            f"Aerodynamic folder not found: {AERO_FOLDER}"
        )

    aero_files = sorted(AERO_FOLDER.rglob("*.txt"))

    print("Aerodynamic files found:", len(aero_files))

    operating_records = []
    traverse_records = []
    file_status_records = []

    for file_path in aero_files:

        lines = read_text_file(file_path)

        # ----------------------------------------------------
        # Extract operating conditions
        # ----------------------------------------------------

        operating_values = None

        for index, line in enumerate(lines):

            if "T01 [K]" in line:

                for next_line in lines[index + 1:]:

                    values = next_line.split()

                    if len(values) >= 9:
                        try:
                            numbers = [
                                float(value) for value in values[1:9]
                            ]

                            operating_values = {
                                "Test": values[0],
                                "T01_K": numbers[0],
                                "P1_Pa": numbers[1],
                                "P01_Pa": numbers[2],
                                "Tu_percent": numbers[3],
                                "M2s": numbers[4],
                                "Re2s": numbers[5],
                                "Psi_percent": numbers[6],
                                "Alpha2_deg": numbers[7]
                            }

                            break

                        except ValueError:
                            continue

                break

        if operating_values is not None:
            operating_values["Source_File"] = file_path.name
            operating_records.append(operating_values)

        # ----------------------------------------------------
        # Find traverse section
        # ----------------------------------------------------

        traverse_header = None

        for index, line in enumerate(lines):

            if "X [mm]" in line:
                traverse_header = index
                break

        file_measurements = []

        if traverse_header is not None:

            for line_number, line in enumerate(
                lines[traverse_header + 1:],
                start=traverse_header + 2
            ):

                values = line.split()

                if len(values) == 4:
                    try:
                        numbers = [float(value) for value in values]

                        file_measurements.append({
                            "Source_File": file_path.name,
                            "Source_Line": line_number,
                            "X_mm": numbers[0],
                            "P2": numbers[1],
                            "P02": numbers[2],
                            "Yaw": numbers[3]
                        })

                    except ValueError:
                        continue

        traverse_records.extend(file_measurements)

        # ----------------------------------------------------
        # Record file inspection status
        # ----------------------------------------------------

        file_status_records.append({
            "Filename": file_path.name,
            "Operating_Conditions": operating_values is not None,
            "Traverse_Header": traverse_header is not None,
            "Traverse_Measurements": len(file_measurements)
        })

    # Create DataFrames.
    operating_df = pd.DataFrame(
        operating_records,
        columns=[
            "Test",
            "T01_K",
            "P1_Pa",
            "P01_Pa",
            "Tu_percent",
            "M2s",
            "Re2s",
            "Psi_percent",
            "Alpha2_deg",
            "Source_File"
        ]
    )

    traverse_df = pd.DataFrame(
        traverse_records,
        columns=[
            "Source_File",
            "Source_Line",
            "X_mm",
            "P2",
            "P02",
            "Yaw"
        ]
    )

    status_df = pd.DataFrame(
        file_status_records,
        columns=[
            "Filename",
            "Operating_Conditions",
            "Traverse_Header",
            "Traverse_Measurements"
        ]
    )

    # --------------------------------------------------------
    # Export aerodynamic test datasets
    # --------------------------------------------------------

    operating_file = (
        AERO_OUTPUT_FOLDER /
        "aerodynamic_operating_conditions.csv"
    )

    traverse_file = (
        AERO_OUTPUT_FOLDER /
        "aerodynamic_traverse_measurements.csv"
    )

    status_file = (
        AERO_OUTPUT_FOLDER /
        "aerodynamic_file_status.csv"
    )

    operating_df.to_csv(operating_file, index=False)
    traverse_df.to_csv(traverse_file, index=False)
    status_df.to_csv(status_file, index=False)

    # --------------------------------------------------------
    # Display validation information
    # --------------------------------------------------------

    print("\nAerodynamic preprocessing completed.")

    print("Files inspected:", len(status_df))
    print("Operating-condition records:", len(operating_df))
    print("Traverse measurements:", len(traverse_df))

    print("\nOperating-condition missing values:")
    print(operating_df.isnull().sum())

    print("\nTraverse missing values:")
    print(traverse_df.isnull().sum())

    print("\nFiles without traverse measurements:")
    print(
        status_df[
            status_df["Traverse_Measurements"] == 0
        ]["Filename"].tolist()
    )

    print("\nSaved test files:")
    print(operating_file)
    print(traverse_file)
    print(status_file)

    return operating_df, traverse_df, status_df


# ============================================================
# 5. MAIN PROGRAM
# ============================================================

def main():

    print("\nAEROTWIN LS-94 DATA PREPROCESSING")
    print("=" * 60)

    thermal_df = process_thermal_data()

    operating_df, traverse_df, status_df = (
        process_aerodynamic_data()
    )

    print("\n" + "=" * 60)
    print("PREPROCESSING SUMMARY")
    print("=" * 60)

    print("Thermal dataset:", thermal_df.shape)
    print("Aerodynamic operating conditions:", operating_df.shape)
    print("Aerodynamic traverse measurements:", traverse_df.shape)
    print("Aerodynamic file status:", status_df.shape)

    print("\nPreprocessing finished.")


if __name__ == "__main__":
    main()
