import pandas as pd

df = pd.read_csv("datasets/processed/aerotwin_thermal_dataset.csv")
print("Rows, columns:", df.shape)
print("\nColumn names:")
print(list(df.columns))
print("\nFirst 5 rows:")
print(df.head())
print("\nSummary:")
print(df.describe())
print("\nMissing values per column:")
print(df.isnull().sum())