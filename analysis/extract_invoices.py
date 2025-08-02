import pandas as pd

# Cargar el dataset limpio
df = pd.read_csv("data/clean/OnlineRetail_clean.csv")

# Filtrar columnas relevantes
invoices = df[["InvoiceNo", "CustomerID", "InvoiceDate"]].drop_duplicates()

# Crear columna IsCancelled
invoices["IsCancelled"] = invoices["InvoiceNo"].apply(lambda x: x.startswith("C"))

# Guardar como CSV
invoices.to_csv("data/clean/invoices.csv", index=False)

print("✅ Archivo invoices.csv creado correctamente.")
