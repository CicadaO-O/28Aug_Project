import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import skew, kurtosis

data = np.random.exponential(scale=2, size=1000)

# Calculate skewness and kurtosis
skew_val = skew(data)
kurt_val = kurtosis(data)

print("Skewness:", skew_val)
print("Kurtosis:", kurt_val)

plt.hist(data, bins=30, edgecolor="black", alpha=0.7, density=True)
plt.title(f"Skewness & Kurtosis\nSkew = {skew_val:.2f}, Kurtosis = {kurt_val:.2f}")
plt.xlabel("Values")
plt.ylabel("Density")

plt.show()
