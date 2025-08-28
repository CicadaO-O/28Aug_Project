import numpy as np
import matplotlib.pyplot as plt

dice_rolls = np.random.randint(1, 7, size=1000)

plt.hist(dice_rolls, bins=np.arange(1, 8)-0.5, edgecolor="black", alpha=0.7)
plt.xticks([1, 2, 3, 4, 5, 6])
plt.title("Random Variable: Dice Rolls (1000 samples)")
plt.xlabel("Dice")
plt.ylabel("Frequency")
plt.show()

