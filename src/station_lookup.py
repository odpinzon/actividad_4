import pandas as pd

df = pd.read_csv(
    "../data/transmilenio_clustered.csv"
)

estacion = input(
    "Ingrese una estación: "
)

resultado = df[
    df["Estacion"] == estacion
]

print(resultado)