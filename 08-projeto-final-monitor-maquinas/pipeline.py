"""Executa e corrige as etapas. Não edite."""
import importlib, inspect, linecache, traceback
from pathlib import Path
import numpy as np, pandas as pd

BASE = Path(__file__).parent
S = ["temperatura", "vibracao", "corrente"]
# (função, título, pontos, dica exibida quando o resultado está incorreto)
ETAPAS = [
 ("etapa1_diagnostico", "Diagnóstico da base", 5, "Confira linhas, colunas, vazios e repetidos."),
 ("etapa2_textos", "Textos inconsistentes", 10, "Ainda há categorias fora da lista válida."),
 ("etapa3_duplicados", "Registros duplicados", 10, "Cada id deve aparecer uma única vez."),
 ("etapa4_tipos", "Tipos de dados", 15, "Confira os tipos e se alguma vírgula ou data foi perdida."),
 ("etapa5_inconsistentes", "Valores impossíveis", 15, "Compare mínimos e máximos com a ficha técnica."),
 ("etapa6_ausentes", "Valores ausentes", 15, "Não deve sobrar vazio. Confira turnos e medianas."),
 ("etapa7_selecao", "Seleção e preparação", 10, "Confira as colunas finais e a ordenação."),
 ("etapa8_escalas", "Normalização e padronização", 10, "Min-Max vai de 0 a 1; z-score tem média 0 e desvio 1."),
 ("etapa9_indicadores", "Indicadores de análise", 10, "Revise o agrupamento e as estatísticas."),
]

def carregar():
    return pd.read_csv(BASE / "dados" / "sensores.csv", dtype=str, encoding="utf-8-sig")

def conferir(n, r):
    if n == 1:
        return [int(r[k]) for k in ("linhas","colunas","ausentes","duplicados")] == [5340,8,1684,97]
    if n == 2:
        validos = {"maquina":{"M01","M02","M03","M04"}, "turno":{"manha","tarde","noite"}, "status":{"ok","alerta","falha"}}
        return all(set(r[c].dropna()) == v for c, v in validos.items())
    if n == 3:
        return len(r) == 5240 and r["id"].nunique() == 5240
    if n == 4:
        return (all(pd.api.types.is_numeric_dtype(r[c]) for c in S + ["id"])
                and pd.api.types.is_datetime64_any_dtype(r["data_hora"])
                and [int(r[c].count()) for c in S + ["data_hora"]] == ESPERADO_VALIDOS)
    if n == 5:
        lim = {"temperatura":(40,120), "vibracao":(0,2), "corrente":(1,30)}
        return len(r) == 5240 and all(r[c].min() >= a and r[c].max() <= b and r[c].count() > 4500 for c,(a,b) in lim.items())
    if n == 6:
        h = r["data_hora"].dt.hour
        turno = np.select([h.between(6,13), h.between(14,21)], ["manha","tarde"], "noite")
        return (5000 < len(r) < 5240 and int(r.count().min()) == len(r) and (r["turno"] == turno).all()
                and "nao_informado" in set(r["status"]))
    if n == 7:
        cols = {"data_hora","data","hora","maquina","turno","status", *S}
        return set(r.columns) == cols and r["data_hora"].is_monotonic_increasing and r.index[0] == 0
    if n == 8:
        return all(abs(r[c+"_minmax"].min()) < 1e-9 and abs(r[c+"_minmax"].max()-1) < 1e-9
                   and abs(r[c+"_z"].mean()) < 1e-6 and abs(r[c+"_z"].std()-1) < 0.01 for c in S)
    return (r["resumo"].shape == (8,3) and r["por_maquina"].shape == (4,3)
            and 0 < r["taxa_falha"].mean() < 20 and r["correlacao"].shape == (3,3))

ESPERADO_VALIDOS = [4814, 4745, 4883, 5157]

def executar():
    """Retorna base bruta, base no último passo aprovado, situação das etapas e indicadores."""
    bruto = df = carregar()
    status, indicadores, livre, erro_arquivo, mod = [], None, True, None, None
    try:
        import atividades
        linecache.checkcache()
        mod = importlib.reload(atividades)
    except Exception as e:
        erro_arquivo = f"Erro ao ler atividades.py: {e}"
    for n, (nome, titulo, pontos, dica) in enumerate(ETAPAS, 1):
        item = {"n": n, "titulo": titulo, "pontos": pontos, "estado": "bloqueada", "msg": "Conclua a etapa anterior.", "antes": None, "depois": None}
        status.append(item)
        if not (livre and mod):
            continue
        livre = False
        try:
            func = getattr(mod, nome)
            codigo = "\n".join(l.split("#")[0] for l in inspect.getsource(func).splitlines())
            faltam = codigo.count("_" * 8)
            if faltam:
                item.update(estado="pendente", msg=f"{faltam} lacuna(s) para preencher em {nome}().")
                continue
            r = func(df.copy())
            if not conferir(n, r):
                item.update(estado="revisar", msg=dica)
                continue
            item.update(estado="ok", msg="Etapa concluída.")
            livre = True
            if n == 9:
                indicadores = r
            elif n > 1:
                item.update(antes=len(df), depois=len(r))
                df = r
        except Exception as e:
            item.update(estado="erro", msg=f"{type(e).__name__}: {e}")
            traceback.print_exc()
    return bruto, df, status, indicadores, erro_arquivo
