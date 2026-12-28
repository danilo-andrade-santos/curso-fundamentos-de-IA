"""ARQUIVO DO ALUNO: é o ÚNICO que você deve editar.
Troque cada lacuna pelo código correto, salve e atualize o navegador (F5).
Faça as etapas na ordem. Não mude nomes de funções nem os retornos."""
import pandas as pd

SENSORES = ["temperatura", "vibracao", "corrente"]

# Ficha técnica: faixa fisicamente válida de cada sensor (mínimo, máximo)
LIMITES = {"temperatura": (40, 120),   # °C
           "vibracao": (0, 2),         # mm/s
           "corrente": (1, 30)}        # A


# ETAPA 1 (básico): diagnóstico da base bruta
def etapa1_diagnostico(df):
    # Quantidade de linhas e de colunas (um atributo do DataFrame)
    linhas = df.shape[0]
    colunas = df.shape[1]
    # Total de células vazias na base inteira (identificar, depois somar duas vezes)
    ausentes = df.isna().sum().sum()
    # Quantidade de linhas totalmente repetidas
    duplicados = df.duplicated().sum()
    return {"linhas": linhas, "colunas": colunas,
            "ausentes": ausentes, "duplicados": duplicados}


# ETAPA 2 (básico): padronizar textos inconsistentes
def etapa2_textos(df):
    df = df.copy()
    # Máquinas válidas: M01 a M04. Remova espaços das pontas e use maiúsculas.
    df["maquina"] = df["maquina"].str.strip().str.upper()
    # Corrija as grafias diferentes. "MXX" não existe, então vira ausente.
    df["maquina"] = df["maquina"].replace(
        {"MAQUINA 04": "M04", "M-03": "M03", "MXX": pd.NA})
    # Turnos válidos: manha, tarde, noite (minúsculas e sem acento)
    df["turno"] = df["turno"].str.strip().str.lower()
    df["turno"] = df["turno"].replace({"manhã": "manha", "noturno": "noite"})
    # Status válidos: ok, alerta, falha. "erro" e "indefinido" viram ausentes.
    df["status"] = df["status"].str.strip().str.lower()
    df["status"] = df["status"].replace(["erro", "indefinido"], pd.NA)
    return df


# ETAPA 3 (básico): registros duplicados
def etapa3_duplicados(df):
    # Primeiro remova as linhas totalmente idênticas
    df = df.drop_duplicates()
    # Depois garanta um único registro por identificador, mantendo o primeiro
    df = df.drop_duplicates(subset="id", keep="first")
    return df


# ETAPA 4 (intermediário): tipos de dados
def etapa4_tipos(df):
    df = df.copy()
    df["id"] = df["id"].astype(int)  # número inteiro
    for coluna in SENSORES:
        # Há números escritos com vírgula decimal, como 75,5
        texto = df[coluna].str.strip().str.replace(",", ".")
        # Textos como "erro" devem virar ausentes, sem interromper o programa
        df[coluna] = pd.to_numeric(texto, errors="coerce")
    # Há dois formatos de data: 2026-11-23 07:00 e 23/11/2026 07:00
    datas_iso = pd.to_datetime(df["data_hora"], format="%Y-%m-%d %H:%M", errors="coerce")
    datas_br = pd.to_datetime(df["data_hora"], format="%d/%m/%Y %H:%M", errors="coerce")
    # Onde a primeira conversão falhou, use o resultado da segunda
    df["data_hora"] = datas_iso.fillna(datas_br)
    return df


# ETAPA 5 (intermediário): valores impossíveis (-999, 999, negativos etc.)
def etapa5_inconsistentes(df):
    df = df.copy()
    for coluna, (minimo, maximo) in LIMITES.items():
        # Verdadeiro quando está abaixo do mínimo OU acima do máximo
        abaixo = df[coluna] < minimo
        acima = df[coluna] > maximo
        fora = abaixo | acima
        # Marque esses valores como ausentes (não apague a linha inteira)
        df.loc[fora, coluna] = float("NaN")
    return df


# ETAPA 6 (avançado): valores ausentes
def etapa6_ausentes(df):
    # Sem data ou sem máquina o registro não pode ser rastreado: remova
    df = df.dropna(subset=["maquina", "data_hora"])

    # O turno tem vazios e, em alguns registros, contradiz o horário.
    # Recalcule TODOS pela hora:
    # manha: 06h às 13h | tarde: 14h às 21h | noite: 22h às 05h
    def turno_pela_hora(hora):
        if 6 <= hora < 14:
            return "manha"
        if 14 <= hora < 22:
            return "tarde"
        return "noite"

    df["turno"] = df["data_hora"].dt.hour.apply(turno_pela_hora)

    # Sensores: preencha com a MEDIANA da própria máquina
    for coluna in SENSORES:
        mediana = df.groupby("maquina")[coluna].transform("median")
        df[coluna] = df[coluna].fillna(mediana)

    # Não invente o estado da máquina: registre como "nao_informado"
    df["status"] = df["status"].fillna("nao_informado")
    return df


# ETAPA 7 (avançado): preparar e selecionar colunas
def etapa7_selecao(df):
    df = df.copy()
    df["data"] = df["data_hora"].dt.date      # somente a data
    df["hora"] = df["data_hora"].dt.hour      # somente a hora (0 a 23)
    # Remova a coluna que serve apenas como identificador
    df = df.drop(columns=["id"])
    # Ordene no tempo e recrie o índice
    return df.sort_values("data_hora").reset_index(drop=True)


# ETAPA 8 (avançado): normalização e padronização
def etapa8_escalas(df):
    df = df.copy()
    for coluna in SENSORES:
        s = df[coluna]
        # Min-Max: resultado entre 0 e 1
        df[coluna + "_minmax"] = (s - s.min()) / (s.max() - s.min())
        # Padronização z-score: média 0 e desvio padrão 1
        df[coluna + "_z"] = (s - s.mean()) / s.std()
    return df


# ETAPA 9 (análise): indicadores exibidos na página Análise
def etapa9_indicadores(df):
    # Estatísticas descritivas dos sensores
    resumo = df[SENSORES].describe()
    # Média de cada sensor por máquina
    por_maquina = df.groupby("maquina")[SENSORES].mean()
    # Percentual de registros com falha em cada máquina
    taxa_falha = (df["status"].eq("falha")).groupby(df["maquina"]).mean() * 100
    # Correlação entre os sensores
    correlacao = df[SENSORES].corr()
    return {"resumo": resumo, "por_maquina": por_maquina,
            "taxa_falha": taxa_falha, "correlacao": correlacao}
