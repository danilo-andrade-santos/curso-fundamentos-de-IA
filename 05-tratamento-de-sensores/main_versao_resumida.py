import matplotlib.pyplot as plt 
import pandas as pd 

df = pd.read_csv("sensores.csv").drop_duplicates().copy()

print("[DADOS] Dados Coletados")
print("[DADOS] Dados Copiados")
print("[DADOS] Dados Filtrados - Sem Duplicatas")

df["maquina"] = df["maquina"].astype(str).str.strip().str.upper()
print("[DADOS] Dados Padronizados em 'maquina'")

df["status"] = df["status"].astype(str).str.strip().str.lower()
print("[DADOS] Dados Padronizados em 'status'")

df["data_hora"] = pd.to_datetime(df["data_hora"], errors="coerce")
print("[DADOS] Dados Padronizados em 'data_hora'")

df["temperatura"] = pd.to_numeric(df["temperatura"], errors="coerce")
df.loc[(df["temperatura"] < 0 ) | (df["temperatura"] > 200), "temperatura"] = pd.NA
print("[DADOS] Dados Padronizados em 'temperatura'")

df["vibracao"] = pd.to_numeric(df["vibracao"].astype(str).str.strip().str.replace(",", ".", regex=False),
                                errors="coerce",
                                )
df.loc[df["vibracao"] < 0, "vibracao"] = pd.NA

print("Total de registros válidos: ", len(df))
print("\nMédia de temperatura por máquina: ")
print(df.groupby("maquina")["temperatura"].mean().round(2))
print("\nContagem por Status: ")
print(df["status"].value_counts())

