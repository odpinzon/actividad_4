import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "../data/transmilenio_clustered.csv"
)

plt.figure(figsize=(10,6))

plt.scatter(
    df["PasajerosEstimados"],
    df["BusesHora"],
    c=df["Cluster"]
)

plt.xlabel("Pasajeros")
plt.ylabel("Buses por Hora")
plt.title("Clusters de Estaciones")

plt.savefig(
    "../docs/clusters.png"
)

plt.show()