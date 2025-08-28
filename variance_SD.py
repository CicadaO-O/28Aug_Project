import numpy as np
import matplotlib.pyplot as plt
data = [5, 7, 7, 8, 8, 8, 9, 10, 10, 11]

variance = np.var(data)
std_dev = np.std(data)
mean_val = np.mean(data)

print("Variance:", variance)
print("Standard Deviation:", std_dev)

plt.hist(data, bins=6, edgecolor='black', alpha=0.6)
plt.title("Variance & Standard Deviation Visualization")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.axvline(mean_val, color='red', linestyle='dashed', linewidth=2, label=f"Mean = {mean_val:.2f}")


plt.axvline(mean_val - std_dev, color='green', linestyle='dotted', linewidth=2, label=f"Mean - SD = {mean_val-std_dev:.2f}")
plt.axvline(mean_val + std_dev, color='green', linestyle='dotted', linewidth=2, label=f"Mean + SD = {mean_val+std_dev:.2f}")

plt.legend()
plt.show()
