import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.impute import SimpleImputer

# Sample dataset
data = {
    'Age': [25, np.nan, 30, 22, 28],
    'Salary': [50000, 60000, 55000, np.nan, 65000],
    'Department': ['HR', 'IT', 'IT', 'HR', 'Finance']
}

df = pd.DataFrame(data)

# --- Before Pre-processing ---
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.bar(df.index, df['Age'], color='skyblue')
plt.title("Original Age (with NaN)")
plt.xlabel("Index")
plt.ylabel("Age")

plt.subplot(1, 3, 2)
plt.bar(df.index, df['Salary'], color='lightgreen')
plt.title("Original Salary (with NaN)")
plt.xlabel("Index")
plt.ylabel("Salary")

plt.subplot(1, 3, 3)
plt.bar(df.index, df['Department'].astype('category').cat.codes, color='lightcoral')
plt.title("Original Department (categories as codes)")
plt.xlabel("Index")
plt.ylabel("Dept Code")

plt.tight_layout()
plt.show()

# --- Data Pre-processing ---
# Handle missing values
imputer = SimpleImputer(strategy='mean')
df[['Age', 'Salary']] = imputer.fit_transform(df[['Age', 'Salary']])

# Encode categorical variable
le = LabelEncoder()
df['Department'] = le.fit_transform(df['Department'])

# Scale features
scaler = StandardScaler()
df[['Age', 'Salary']] = scaler.fit_transform(df[['Age', 'Salary']])

# --- After Pre-processing ---
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.bar(df.index, df['Age'], color='skyblue')
plt.title("Preprocessed Age (Standardized)")
plt.xlabel("Index")
plt.ylabel("Age (scaled)")

plt.subplot(1, 3, 2)
plt.bar(df.index, df['Salary'], color='lightgreen')
plt.title("Preprocessed Salary (Standardized)")
plt.xlabel("Index")
plt.ylabel("Salary (scaled)")

plt.subplot(1, 3, 3)
plt.bar(df.index, df['Department'], color='lightcoral')
plt.title("Encoded Department")
plt.xlabel("Index")
plt.ylabel("Dept Code")

plt.tight_layout()
plt.show()

