import pandas as pd

df = pd.read_csv("backend/data/thermal_clean.csv")
t = df[(df["Test"] == "TF010213") & (df["Side"] == "Suction")]
print("rows:", len(t), "| distinct Source_Line:", t["Source_Line"].nunique())
print(t.sort_values("Source_Line")[["Source_Line", "S_mm", "Tw_in_K", "h_W_m2K"]].head(40).to_string())