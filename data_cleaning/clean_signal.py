import matplotlib.pyplot as plt
from scipy import signal
import wfdb



# load noisy record (ecg_id = 8)
path = "ptbxl/records500/00000/00008_hr"
sig, meta = wfdb.rdsamp(path)
fs = meta["fs"]
# take Lead II (index 1)
raw = sig[:, 1]
# 1. remove 50 Hz powerline noise
b_notch, a_notch = signal.iirnotch(50.0, 30.0, fs)
no_50hz = signal.filtfilt(b_notch, a_notch, raw)
# 2. keep frequencies between 0.5 and 40 Hz
b_band, a_band = signal.butter(4, [0.5, 40.0], btype="bandpass", fs=fs)
clean = signal.filtfilt(b_band, a_band, no_50hz)
# plot before and after
t = [i / fs for i in range(len(raw))]
plt.figure(figsize=(12, 6))
plt.subplot(2, 1, 1)
plt.plot(t, raw, color="red", linewidth=0.8)
plt.title("Raw ECG (Lead II)")
plt.ylabel("mV")
plt.subplot(2, 1, 2)
plt.plot(t, clean, color="green", linewidth=0.8)
plt.title("Cleaned ECG (0.5 - 40 Hz + 50 Hz Notch)")
plt.xlabel("Time (s)")
plt.ylabel("mV")
plt.tight_layout()
plt.savefig("ecg8_cleaned.png", dpi=150)
print("saved ecg8_cleaned.png")