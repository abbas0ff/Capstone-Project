import numpy as np
import pandas as pd

df = pd.read_csv("ptbxl/ptbxl_database.csv", index_col="ecg_id")

# fix fake age valuess
df.loc[df["age"] > 120, "age"] = np.nan
print("max age:", df["age"].max())
print("mean age:", round(df["age"].mean(), 2))
# strip extra commas and spaceses
noise_cols = [
    "baseline_drift",
    "static_noise",
    "burst_noise",
    "electrodes_problems",
]
for c in noise_cols:
    df[c] = df[c].str.strip(" ,")
# empty strings  goint to the real missing values
df[noise_cols] = df[noise_cols].replace("", np.nan)
print("burst:", df["burst_noise"].notna().sum())
# mark noisy records
df["has_noise"] = df[noise_cols].notna().any(axis=1)
print("noisy:", df["has_noise"].sum())
print("clean:", (~df["has_noise"]).sum())

df.to_csv("clean_database.csv")