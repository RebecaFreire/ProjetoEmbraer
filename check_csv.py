import pandas as pd

# Ler o CSV gerado pelo pipeline
df = pd.read_csv("metrics_aircraft.csv")

# Mostrar as primeiras linhas
print("Pré-visualização do CSV:")
print(df.head())

# Estatísticas descritivas
print("\nEstatísticas rápidas:")
print(df.describe())

# Ordenar por custo de manutenção
print("\nOrdenado por custo de manutenção:")
print(df.sort_values(by="total_maintenance_cost", ascending=False))

# Filtrar aeronaves com disponibilidade abaixo de 90%
print("\nAeronaves com disponibilidade < 90%:")
print(df[df["availability_ratio"] < 0.9])
