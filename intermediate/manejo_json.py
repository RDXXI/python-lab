import json

data = {"nombre": "Rubén", "edad": 32, "lenguaje": "Python"}

with open("data.json", "w") as f:
    json.dump(data, f)

with open("data.json", "r") as f:
    cargado = json.load(f)

print("Datos cargados:", cargado)
