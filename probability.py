import numpy as np
import matplotlib.pyplot as plt
tosses = np.random.choice([0, 1], size=1000)
running_prob = np.cumsum(tosses) / (np.arange(1, 1001))

plt.plot(running_prob, label="Estimated Probability of Heads")
plt.axhline(0.5, color="red", linestyle="dashed", label="Theoretical Probability (0.5)")
plt.title("Probability of Heads in Coin Toss Simulation")
plt.xlabel("Number of Tosses")
plt.ylabel("Probability")
plt.legend()
plt.show()
