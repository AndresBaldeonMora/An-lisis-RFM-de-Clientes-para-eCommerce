import pandas as pd

# Cargar el archivo CSV
df = pd.read_csv("C:/Users/andre/Downloads/ecommerce-portfolio/data/raw/Online_Retail.csv", encoding="latin1")

# Ver las primeras filas
print(df.head())

# Ver nombres de columnas
print(df.columns)

# Ver información general del DataFrame
print(df.info())

# Ver cantidad de valores nulos por columna
print(df.isnull().sum())