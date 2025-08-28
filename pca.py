import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

np.random.seed(0)
data = np.random.rand(100, 10)
df = pd.DataFrame(data, columns=[f'F{i}' for i in range(1, 11)])

scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)

pca = PCA(n_components=2)
pca_data = pca.fit_transform(scaled_data)
plt.scatter(pca_data[:, 0], pca_data[:, 1], alpha=0.7, color='purple')
plt.title("PCA: 10D → 2D")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.show()

print("Explained variance ratio:", pca.explained_variance_ratio_)
print("Total variance explained by 2 components:", np.sum(pca.explained_variance_ratio_))
