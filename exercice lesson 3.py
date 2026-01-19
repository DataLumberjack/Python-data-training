import pandas as pd
import numpy as np
from sklearn.cluster import KMeans

# Load data from CSV file
data = pd.read_csv('/Users/martinravelo/Downloads/SP500Data1.csv')

# Select only closing prices
prices = data.iloc[:, 1:].values

# Scale the data
mean = np.mean(prices, axis=0)
std = np.std(prices, axis=0)
prices_scaled = (prices - mean) / std

# Cluster the stocks
n_clusters = 10
kmeans = KMeans(n_clusters=n_clusters, random_state=42)
cluster_labels = kmeans.fit_predict(prices_scaled)

# Print the top two correlated stocks in each cluster
for i in range(n_clusters):
    stocks_in_cluster = np.where(cluster_labels == i)[0]
    corr_matrix = np.corrcoef(prices_scaled[:, stocks_in_cluster], rowvar=False)
    np.fill_diagonal(corr_matrix, -2)
    max_cols = np.unravel_index(np.argmax(corr_matrix), corr_matrix.shape)
    stock_1 = data.columns[1:][stocks_in_cluster[max_cols[0]]]
    stock_2 = data.columns[1:][stocks_in_cluster[max_cols[1]]]
    print(f"Cluster {i+1}: ({stock_1}, {stock_2})")


# Import necessary libraries
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans, AgglomerativeClustering, AffinityPropagation
import matplotlib.pyplot as plt

# Load and clean the data
df = pd.read_csv('/Users/martinravelo/Downloads/SP500Data1.csv')
df.drop(['Symbol', 'Name'], axis=1, inplace=True)
df.dropna(inplace=True)

# Create features average returns and volatility
df['Average_Returns'] = df.mean(axis=1)
df['Volatility'] = df.std(axis=1)

# Evaluate KMeans method
kmeans = KMeans(n_clusters=4, random_state=0).fit(df[['Average_Returns', 'Volatility']])
df['Cluster_KMeans'] = kmeans.labels_

# Evaluate Hierarchical Clustering (Agglomerative Clustering) method
agglom = AgglomerativeClustering(n_clusters=4).fit(df[['Average_Returns', 'Volatility']])
df['Cluster_Agglom'] = agglom.labels_

# Evaluate Affinity Propagation method
aff_prop = AffinityPropagation(random_state=0).fit(df[['Average_Returns', 'Volatility']])
df['Cluster_AffProp'] = aff_prop.labels_


# Visualize the results of clustering
plt.figure(figsize=(12, 6))

plt.scatter(features["Returns"], features["Volatility"], c=kmeans.labels_, cmap='rainbow')
plt.xlabel("Average Returns")
plt.ylabel("Volatility")
plt.title("KMeans Clustering Results")

plt.show()

plt.figure(figsize=(12, 6))
             
plt.scatter(features["Returns"], features["Volatility"], c=agglo_clust.labels_, cmap='rainbow')
plt.xlabel("Average Returns")
plt.ylabel("Volatility")
plt.title("Agglomerative Clustering Results")

plt.show()

plt.figure(figsize=(12, 6))

plt.scatter(features["Returns"], features["Volatility"], c=aff_prop.labels_, cmap='rainbow')
plt.xlabel("Average Returns")
plt.ylabel("Volatility")
plt.title("Affinity Propagation Results")

plt.show()


# Identify pair trade candidates based on clustering results
pairs_kmeans = []
pairs_agglo = [] 
pairs_aff_prop = []

for i in range(kmeans.n_clusters):
    cluster = pd.Series(kmeans.labels_ == i, index=features.index)
    members = cluster[cluster].index.tolist()
    data = df[members]
    corr_matrix = data.corr()
    pairs = pd.DataFrame(np.tril(corr_matrix, k=-1), columns=members, index=members)
    pairs = pairs.stack().reset_index()
    pairs.columns = ['Stock 1', 'Stock 2', 'Correlation']
    pairs.sort_values(by=['Correlation'], ascending=False, inplace=True)
    pairs = pairs.loc[pairs['Correlation'].between(0.9, 1)]
    pairs_kmeans.append(pairs)
    
for i in range(agglo_clust.n_clusters):
    cluster = pd.Series(agglo_clust.labels_ == i, index=features.index)
    members = cluster[cluster].index.tolist()
    data = df[members]
    corr_matrix = data.corr()
    pairs = pd.DataFrame(np.tril(corr_matrix, k=-1), columns=members, index=members)
    pairs = pairs.stack().reset_index()
    pairs.columns = ['Stock 1', 'Stock 2', 'Correlation']
    pairs.sort_values(by=['Correlation'], ascending=False, inplace=True)
    pairs = pairs.loc[pairs['Correlation'].between(0.9, 1)]
    pairs_agglo.append(pairs)
    
cluster_centers_indices = aff_prop.cluster_centers_indices_
labels = aff_prop.labels_
unique_labels = set(labels)
pairs_aff_prop = []

for label in unique_labels:
    members = list(features.index[labels==label])
    data = df[members]
    corr_matrix = data.corr()
    pairs = pd.DataFrame(np.tril(corr_matrix, k=-1), columns=members, index=members)
    pairs = pairs.stack().reset_index()
    pairs.columns = ['Stock 1', 'Stock 2', 'Correlation']
    pairs.sort_values(by=['Correlation'], ascending=False, inplace=True)
    pairs = pairs.loc[pairs['Correlation'].between(0.9, 1)]
    pairs_aff_prop.append(pairs)

# Print out pairs-trade candidates from the clustering results
print("KMeans clusters:\n")
for i in range(kmeans.n_clusters):
    print("Cluster ", i+1)
    print(pairs_kmeans[i][:10])
    print("------------------------\n")
    
print("Agglomerative Clustering clusters:\n")
for i in range(agglo_clust.n_clusters):
    print("Cluster ", i+1)
    print(pairs_agglo[i][:10])
    print("------------------------\n")
    
print("Affinity Propagation clusters:\n")
for i in range(len(cluster_centers_indices)):
    print("Cluster ", i+1)
    print(pairs_aff_prop[i][:10])
    print("------------------------\n")
