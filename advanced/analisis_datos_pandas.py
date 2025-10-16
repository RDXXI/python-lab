import pandas as pd

data = {
    "nombre": ["Ana", "Luis", "Carlos"],
    "edad": [25, 30, 22],
    "ciudad": ["Quito", "Guayaquil", "Cuenca"]
}

df = pd.DataFrame(data)
print(df.describe())
