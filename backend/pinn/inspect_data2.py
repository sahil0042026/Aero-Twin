import pandas as pd

df = pd.read_csv("datasets/processed/aerotwin_thermal_dataset.csv")
cols = ["Test", "Side", "S_mm", "Tw_in_K", "h_W_m2K", "T01_K",
        "Tu_percent", "M2s", "Re2s", "Tw_av_initial_K"]

print("Number of tests:", df["Test"].nunique())
print("\nRows per side:")
print(df["Side"].value_counts())
print("\nRows per test:")
print(df.groupby("Test").size().describe())
print("\nFirst 15 rows:")
print(df[cols].head(15).to_string())
print("\nSummary of key columns:")
print(df[cols].describe().to_string())