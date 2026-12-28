import pandas as pd
import matplotlib.pyplot as plt

# TODO: carregue o arquivo 'sensores.csv' no DataFrame df
df = pd.read_csv("sensores.csv")

print("Formato (linhas, colunas):", df.shape)
print("\nDuplicatas exatas:", df.duplicated().sum())
print("\nValores nulos por coluna:")
print(df.isna().sum())
print("\nPrimeiras linhas:")
print(df.head())

df_limpo = df.copy()

# TODO: remova linhas duplicadas exatas
df_limpo = df_limpo.drop_duplicates()

# TODO: padronize 'maquina' (remova espaços com .strip() e converta para MAIÚSCULAS com .upper())
df_limpo["maquina"] = df["maquina"].astype(str).str.strip().str.upper()

# TODO: padronize 'status' (remova espaços com .strip() e converta para minúsculas com .lower())
df_limpo["status"] = df["status"].astype(str).str.strip().str.lower()

print("Máquinas únicas:", sorted(df_limpo["maquina"].dropna().unique()))
print("Contagem por status:\n", df_limpo["status"].value_counts(dropna=False))

# TODO: converta 'data_hora' para datetime usando errors='coerce'
df_limpo["data_hora"] = pd.to_datetime(df["data_hora"], errors="coerce")

# TODO: limpe 'vibracao' (troque ',' por '.', converta com pd.to_numeric(..., errors='coerce'))
df_limpo["vibracao"] = pd.to_numeric(df["vibracao"].astype(str).str.strip().str.replace(",", ".", regex=False),
                                errors="coerce",
                                )
df_limpo.loc[df_limpo["vibracao"] < 0, "vibracao"] = pd.NA

# TODO: limpe 'temperatura' (converta para numérico e substitua valores < 0 ou > 200 por pd.NA)
df_limpo["temperatura"] = pd.to_numeric(df_limpo["temperatura"], errors="coerce")
df_limpo.loc[(df_limpo["temperatura"] < 0) | (df_limpo["temperatura"] > 200), "temperatura"] = pd.NA

print("Valores nulos após a limpeza:")
print(df_limpo[["data_hora", "temperatura", "vibracao", "corrente"]].isna().sum())

# TODO: calcule a média de 'temperatura' e 'vibracao' agrupadas por 'maquina'
resumo_maquinas = (df_limpo.groupby("maquina")["temperatura"].mean().round(2))
print(resumo_maquinas)

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

# TODO: preencha o Gráfico 1 (barras da temperatura média por máquina)
media_temp = df_limpo.groupby("maquina")["temperatura"].mean().sort_index()
axes[0].bar(media_temp.index, media_temp.values, color="#2b6cb0")
axes[0].set_title("Temperatura Média por Máquina")
axes[0].set_xlabel("Máquina")
axes[0].set_ylabel("Temperatura (°C)")
axes[0].grid(axis="y", linestyle="--", alpha=0.4)

# TODO: preencha o Gráfico 2 (barras da contagem de registros por 'status')
cont_status = df_limpo["status"].value_counts()
axes[1].bar(cont_status.index, cont_status.values, color=["#2f855a", "#c53030"])
axes[1].set_title("Registros por Status")
axes[1].set_xlabel("Status")
axes[1].set_ylabel("Quantidade")
axes[1].grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()