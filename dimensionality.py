import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

np.random.seed(0)
data = np.random.rand(100, 5) 
df = pd.DataFrame(data, columns=['F1','F2','F3','F4','F5'])

scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)

pca = PCA(n_components=2)
pca_data = pca.fit_transform(scaled_data)
plt.scatter(pca_data[:, 0], pca_data[:, 1], alpha=0.7, color='blue')
plt.title("PCA: 5D → 2D")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.show()
print("Explained variance ratio:", pca.explained_variance_ratio_)
