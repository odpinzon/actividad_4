import pandas as pd

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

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

labels = model.fit_predict(X_scaled)

score = silhouette_score(
    X_scaled,
    labels
)

print(
    f"Coeficiente de Silueta: {score:.3f}"
)