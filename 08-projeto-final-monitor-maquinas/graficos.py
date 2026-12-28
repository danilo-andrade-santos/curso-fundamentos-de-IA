"""Gráficos da página Análise. Não edite."""
import base64, io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

S = ["temperatura", "vibracao", "corrente"]
sns.set_theme(style="whitegrid")

def png(fig):
    b = io.BytesIO()
    fig.tight_layout(); fig.savefig(b, format="png", dpi=100); plt.close(fig)
    return base64.b64encode(b.getvalue()).decode()

def gerar(df, ind):
    out = []
    for titulo, tipo, pergunta in [
        ("Distribuição dos sensores", "hist", "Há valores muito distantes do restante?"),
        ("Variação por máquina", "box", "Alguma máquina se comporta de forma diferente?")]:
        fig, axs = plt.subplots(1, 3, figsize=(12, 3.4))
        for c, ax in zip(S, axs):
            if tipo == "hist":
                sns.histplot(df, x=c, bins=40, ax=ax, color="#176b78")
            else:
                sns.boxplot(df.sort_values("maquina"), x="maquina", y=c, ax=ax, color="#f2b705")
        out.append((titulo, pergunta, png(fig)))
    fig, ax = plt.subplots(figsize=(12, 3.4))
    dia = df.dropna(subset=["data_hora"]).set_index("data_hora")["temperatura"].resample("D").mean()
    ax.plot(dia.index, dia.values, marker="o", color="#c4452d"); ax.set_ylabel("°C"); fig.autofmt_xdate()
    out.append(("Temperatura média por dia", "Existe tendência de alta ou queda?", png(fig)))
    fig, ax = plt.subplots(figsize=(12, 3.8))
    sns.countplot(df.dropna(subset=["status"]), x="maquina", hue="status", ax=ax); ax.set_yscale("log")
    out.append(("Status por máquina (escala logarítmica)", "Onde há mais alertas e falhas?", png(fig)))
    fig, ax = plt.subplots(figsize=(12, 4))
    sns.scatterplot(df, x="temperatura", y="vibracao", hue="status", s=14, ax=ax)
    out.append(("Temperatura e vibração", "Alertas se concentram em alguma região?", png(fig)))
    if ind:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.heatmap(ind["correlacao"], annot=True, fmt=".2f", vmin=-1, vmax=1, cmap="vlag", ax=ax)
        out.append(("Correlação entre sensores", "Algum par varia junto?", png(fig)))
    return out
