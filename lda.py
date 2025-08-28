import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
iris = load_iris()
X = iris.data
y = iris.target
feature_names = iris.feature_names
class_names = iris.target_names

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

lda = LinearDiscriminantAnalysis(n_components=2)
X_lda = lda.fit_transform(X_scaled, y)

colors = ['red', 'green', 'blue']
plt.figure(figsize=(8,6))
for color, i, class_name in zip(colors, [0,1,2], class_names):
    plt.scatter(X_lda[y==i, 0], X_lda[y==i, 1], alpha=0.7, color=color, label=class_name)
plt.title("LDA: Iris Dataset 4D → 2D")
plt.xlabel("LD1")
plt.ylabel("LD2")
plt.legend()
plt.show()
