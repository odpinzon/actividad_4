import pandas as pd
import joblib

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_csv(
    "../data/transmilenio_clustering.csv"
)

X = df[
    [
        "PasajerosEstimados",
        "BusesHora",
        "TiempoEspera"
    ]
]

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

model.fit(X_scaled)

df["Cluster"] = model.labels_

joblib.dump(
    model,
    "../models/kmeans_model.pkl"
)

joblib.dump(
    scaler,
    "../models/scaler.pkl"
)

df.to_csv(
    "../data/transmilenio_clustered.csv",
    index=False
)

print(df.head())
print("Modelo entrenado.")