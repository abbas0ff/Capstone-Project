import os
import numpy as np
import pandas as pd
from scipy import signal
import wfdb

df = pd.read_csv("clean_database.csv", index_col="ecg_id")
noisy_df = df[df["has_noise"]]

os.makedirs("cleaned_100", exist_ok=True)
os.makedirs("cleaned_500", exist_ok=True)

# filters for 100 Hz (0.5-40 Hz bandpass already cuts 50 Hz)
b_100, a_100 = signal.butter(4, [0.5, 40.0], btype="bandpass", fs=100.0)

# filters for 500 Hz (50 Hz notch + 0.5-40 Hz bandpass)
b_notch, a_notch = signal.iirnotch(50.0, 30.0, 500.0)
b_500, a_500 = signal.butter(4, [0.5, 40.0], btype="bandpass", fs=500.0)

total = len(noisy_df)
for i, (ecg_id, row) in enumerate(noisy_df.iterrows(), 1):
  #  for the 100 Hz signas 
  sig_lr, _ = wfdb.rdsamp("ptbxl/" + row["filename_lr"])
  sig_lr = np.nan_to_num(sig_lr)
  clean_lr = signal.filtfilt(b_100, a_100, sig_lr, axis=0)
  np.save(f"cleaned_100/{ecg_id}.npy", clean_lr)
  #  for the 500 Hz signals 
  sig_hr, _ = wfdb.rdsamp("ptbxl/" + row["filename_hr"])
  sig_hr = np.nan_to_num(sig_hr)
  no_50 = signal.filtfilt(b_notch, a_notch, sig_hr, axis=0)
  clean_hr = signal.filtfilt(b_500, a_500, no_50, axis=0)
  np.save(f"cleaned_500/{ecg_id}.npy", clean_hr)
  if i % 1000 == 0 or i == total:
    print(f"done: {i}/{total}")