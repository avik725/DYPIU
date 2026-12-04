# Step 1: Import required libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import load_iris

# Step 2: Load the Iris dataset
iris = load_iris()
X = iris.data
y_true = iris.target

df = pd.DataFrame(X, columns=iris.feature_names)

print("Dataset:")
print(df.head())

# Step 3: Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)

# Step 4: Apply K-Means clustering (3 clusters for 3 Iris species)
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

kmeans.fit(X_scaled)

# Step 5: Assign cluster labels
df["Cluster"] = kmeans.labels_

print("\nCluster Assignments:")
print(df.head())

# Step 6: Display cluster centers
print("\nCluster Centers:")
print(kmeans.cluster_centers_)

# Step 7: Visualize using Matplotlib (using Petal Length vs Petal Width)
plt.figure(figsize=(8, 5))

plt.scatter(
    df["petal length (cm)"],
    df["petal width (cm)"],
    c=df["Cluster"],
    cmap="viridis",
    s=40
)

plt.title("K-Means Clustering on Iris - Matplotlib")
plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.show()

# Step 8: Visualize using Seaborn
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="petal length (cm)",
    y="petal width (cm)",
    hue="Cluster",
    palette="viridis",
    s=60
)

plt.title("K-Means Clustering on Iris - Seaborn")
plt.show()

# Step 9: Display Inertia
print("\nInertia:", kmeans.inertia_)

# Step 10: Elbow Method
inertia_values = []

for k in range(1, 10):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    model.fit(X_scaled)
    inertia_values.append(model.inertia_)

plt.figure(figsize=(8, 5))
plt.plot(range(1, 10), inertia_values, marker="o")

plt.title("Elbow Method - Iris Dataset")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.xticks(range(1, 10))
plt.show()
