import pandas as pd

# Cargar el dataset limpio
df = pd.read_csv("data/clean/OnlineRetail_clean.csv")

# Filtrar productos válidos
df = df[["StockCode", "Description", "UnitPrice"]].dropna()
df = df[df["UnitPrice"] > 0]

# Extraer productos únicos
products = df.drop_duplicates(subset="StockCode")

# Guardar como CSV
products.to_csv("data/clean/products.csv", index=False)

print("✅ Archivo products.csv creado correctamente.")

