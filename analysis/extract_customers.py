import pandas as pd

# Cargar el dataset limpio
df = pd.read_csv("data/clean/OnlineRetail_clean.csv")

# Extraer clientes únicos
customers = df[["CustomerID", "Country"]].drop_duplicates()

# Guardar como CSV para importar a SQL
customers.to_csv("data/clean/customers.csv", index=False)

print("✅ Archivo customers.csv creado correctamente.")
