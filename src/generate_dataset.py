import pandas as pd
import random

estaciones = [
    "Portal Sur",
    "Perdomo",
    "Madelena",
    "Sevillana",
    "Venecia",
    "General Santander",
    "Alqueria",
    "Comuneros",
    "Santa Isabel",
    "Ricaurte",
    "CAD",
    "Paloquemao",
    "Carrera 43",
    "Escuela Militar",
    "Carrera 47",
    "Ferias"
]

datos = []

for _ in range(200):

    estacion = random.choice(estaciones)

    if estacion in ["Portal Sur","Perdomo","Venecia","Ricaurte"]:
        pasajeros = random.randint(1000,1800)
        buses = random.randint(18,30)
        espera = random.randint(1,4)

    elif estacion in ["CAD","Paloquemao","Carrera 43","Escuela Militar"]:
        pasajeros = random.randint(500,1000)
        buses = random.randint(10,18)
        espera = random.randint(4,8)

    else:
        pasajeros = random.randint(200,600)
        buses = random.randint(5,12)
        espera = random.randint(7,12)

    datos.append([
        estacion,
        pasajeros,
        buses,
        espera
    ])

df = pd.DataFrame(
    datos,
    columns=[
        "Estacion",
        "PasajerosEstimados",
        "BusesHora",
        "TiempoEspera"
    ]
)

df.to_csv(
    "../data/transmilenio_clustering.csv",
    index=False
)

print(df.head())
print("Dataset generado.")