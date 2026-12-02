import pandas as pd

df = pd.read_csv("ptbxl/ptbxl_database.csv", index_col="ecg_id")
print("records:", len(df))
# for the missing  vaules
na = df.isnull().sum()
print(na[na > 0])
# noisy columbs 
for c in ["baseline_drift", "static_noise", "burst_noise", "electrodes_problems"]:
    print(c, df[c].notna().sum())


# check age outlier
print(df["age"].describe())
print("age > 120:", (df["age"] > 120).sum())


# recordss with both drift and static noisess
dirty = df[df["baseline_drift"].notna() & df["static_noise"].notna()]
print("both:", len(dirty))
cols = ["filename_lr", "filename_hr", "baseline_drift", "static_noise"]
print(dirty[cols].head())