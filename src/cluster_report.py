import pandas as pd

df = pd.read_csv(
    "../data/transmilenio_clustered.csv"
)

for cluster in sorted(
    df["Cluster"].unique()
):

    print("\n")
    print(f"CLUSTER {cluster}")

    estaciones = (
        df[df["Cluster"] == cluster]
        ["Estacion"]
        .unique()
    )

    for e in estaciones:
        print("-", e)