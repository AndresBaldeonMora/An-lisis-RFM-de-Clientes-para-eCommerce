import pandas as pd

# Cargar el dataset limpio
df = pd.read_csv("data/clean/OnlineRetail_clean.csv")

# Seleccionar columnas necesarias para invoice_items
invoice_items = df[["InvoiceNo", "StockCode", "Quantity", "UnitPrice"]]

# Guardar como CSV limpio
invoice_items.to_csv("data/clean/invoice_items.csv", index=False)

print("✅ invoice_items.csv exportado con UnitPrice.")
