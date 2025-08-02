import pandas as pd

# Cargar el dataset original
df = pd.read_csv("C:/Users/andre/Downloads/ecommerce-portfolio/data/raw/Online_Retail.csv", encoding="latin1")

# Eliminar filas sin CustomerID
df = df.dropna(subset=["CustomerID"])

# Convertir CustomerID a entero
df["CustomerID"] = df["CustomerID"].astype(int)

# Convertir InvoiceDate a datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Crear columna TotalPrice
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

# Crear columna IsCancelled
df["IsCancelled"] = df["InvoiceNo"].astype(str).str.startswith("C")

# 🔍 Eliminar duplicados de clientes
unique_customers = df[["CustomerID", "Country"]].drop_duplicates(subset="CustomerID")

# Guardar dataset limpio
df.to_csv("C:/Users/andre/Downloads/ecommerce-portfolio/data/clean/OnlineRetail_clean.csv", index=False)

# Guardar archivo de clientes únicos
unique_customers.to_csv("C:/Users/andre/Downloads/ecommerce-portfolio/data/clean/customers.csv", index=False)

print("✅ Dataset limpio guardado correctamente.")
print("✅ Archivo customers.csv con clientes únicos guardado correctamente.")
