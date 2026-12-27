import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("datasets/processed/aerotwin_thermal_dataset.csv")
print("Rows before cleaning:", len(df))

# h can't be zero or negative, so remove those rows
bad = df["h_W_m2K"] <= 0
print("Rows with h <= 0 (removed):", bad.sum())
df = df[~bad].copy()
print("Rows after cleaning:", len(df))

# rough heat flux = h * (gas temp - wall temp), assuming T01 is the gas temp
df["q_kW_m2"] = df["h_W_m2K"] * (df["T01_K"] - df["Tw_in_K"]) / 1000
print("\nApproximate heat flux (kW/m2):")
print(df["q_kW_m2"].describe())

# quick summary for each test
print("\nPer-test summary:")
print(df.groupby("Test").agg(points=("S_mm", "size"),
                             gas_T_K=("T01_K", "mean"),
                             wall_T_K=("Tw_in_K", "mean"),
                             mean_h=("h_W_m2K", "mean")).round(1).to_string())

# save the cleaned data
df.to_csv("backend/data/thermal_clean.csv", index=False)

# plot h along the blade surface for the first test
test = df["Test"].iloc[0]
d = df[df["Test"] == test]
plt.figure(figsize=(7, 4))
for side, color in [("Suction", "tab:red"), ("Pressure", "tab:blue")]:
    s = d[d["Side"] == side].sort_values("S_mm")
    plt.plot(s["S_mm"], s["h_W_m2K"], "o-", color=color, label=side)
plt.xlabel("distance along blade surface S (mm)")
plt.ylabel("heat transfer coefficient h (W/m2K)")
plt.title(f"Reference dataset: test {test}")
plt.legend()
plt.savefig("dataset_h_profile.png")
plt.close()
print("\nSaved dataset_h_profile.png and backend/data/thermal_clean.csv")