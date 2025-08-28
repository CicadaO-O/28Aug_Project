import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

data = [1, 2, 2, 3, 4, 5, 5, 5, 6]

mean_val = np.mean(data)
median_val = np.median(data)
mode_val = stats.mode(data, keepdims=True).mode[0]

plt.hist(data, bins=6, edgecolor='black', alpha=0.6)
plt.title("Mean, Median, and Mode Visualization")
plt.xlabel("Values")
plt.ylabel("Frequency")

plt.axvline(mean_val, color='red', linestyle='dashed', linewidth=2, label=f"Mean = {mean_val:.2f}")
plt.axvline(median_val, color='green', linestyle='dashed', linewidth=2, label=f"Median = {median_val}")
plt.axvline(mode_val, color='blue', linestyle='dashed', linewidth=2, label=f"Mode = {mode_val}")

plt.legend()
plt.show()
