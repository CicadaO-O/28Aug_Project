import numpy as np
import matplotlib.pyplot as plt

binomial_samples = np.random.binomial(n=10, p=0.5, size=1000)

plt.hist(binomial_samples, bins=11, edgecolor='black', alpha=0.7)
plt.title("Binomial Distribution (n=10, p=0.5)")
plt.xlabel("Number of Heads in 10 Tosses")
plt.ylabel("Frequency")
plt.show()

normal_samples = np.random.normal(loc=170, scale=10, size=1000)

plt.hist(normal_samples, bins=30, edgecolor='black', alpha=0.7)
plt.title("Normal Distribution (mean=170, std=10)")
plt.xlabel("Height in cm")
plt.ylabel("Frequency")
plt.show()
