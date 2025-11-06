import pandas as pd
import mysql.connector

# Conexão com o MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Pipi080122",   # sua senha
    database="embraer_ops"   # seu banco
)

# Query para extrair dados
query = """
SELECT 
    a.model,
    SUM(f.flight_hours) AS total_flight_hours,
    SUM(m.cost) AS total_maintenance_cost,
    SUM(m.downtime_hours) AS total_downtime
FROM aircraft a
LEFT JOIN flights f ON a.id = f.aircraft_id
LEFT JOIN maintenance m ON a.id = m.aircraft_id
GROUP BY a.model;
"""

# Ler dados no Pandas
df = pd.read_sql(query, conn)

# Calcular métricas adicionais
df["cost_per_flight_hour"] = df["total_maintenance_cost"] / df["total_flight_hours"]
df["availability_ratio"] = df["total_flight_hours"] / (
    df["total_flight_hours"] + df["total_downtime"]
)

# Exportar para CSV
df.to_csv("metrics_aircraft.csv", index=False)

print("Arquivo CSV gerado com sucesso!")
print(df)

# Fechar conexão
conn.close()
