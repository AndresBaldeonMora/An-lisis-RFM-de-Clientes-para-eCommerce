import pandas as pd
import mysql.connector

# Paso 1: Establecer conexión con MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="admin",        
    password="admin123",     
    database="ecommerce_db"
)

# Paso 2: Escribir la consulta SQL
query = "SELECT * FROM rfm_table;"

# Paso 3: Ejecutar consulta y cargar en pandas
rfm_df = pd.read_sql(query, conn)

# Paso 4: Exportar a CSV
rfm_df.to_csv("C:/Users/andre/Downloads/ecommerce-portfolio/data/clean/rfm_table.csv", index=False)

# Paso 5: Cerrar conexión
conn.close()

print("✅ Exportación completada con éxito.")
