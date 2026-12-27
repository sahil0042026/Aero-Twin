import pandas as pd

df = pd.read_csv("backend/data/thermal_clean.csv")

# snapshot number = order of the repeats at the same position
df["snap"] = df.groupby(["Test", "Side", "Source_Line"]).cumcount()

t = df[df["Test"] == "TF010213"]
print("snapshots in this test:", t["snap"].nunique())
print("\nmean wall temp and mean h per snapshot:")
print(t.groupby("snap")[["Tw_in_K", "h_W_m2K"]].mean().round(2).to_string())

print("\nsnapshots per test:")
print(df.groupby("Test")["snap"].nunique().to_string())