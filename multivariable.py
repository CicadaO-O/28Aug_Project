import numpy as np
import matplotlib.pyplot as plt
from numpy.random import multivariate_normal

mean = [0, 0]

cov = [[2, 1],
       [1, 2]]

data = multivariate_normal(mean, cov, size=500)

x, y = data.T 

plt.scatter(x, y, alpha=0.6, edgecolor="black")
plt.title("Multivariate Normal Distribution")
plt.xlabel("X")
plt.ylabel("Y")
plt.axis("equal")
plt.show()
