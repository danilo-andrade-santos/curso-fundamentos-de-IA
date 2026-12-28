import sys
sys.dont_write_bytecode = True
from flask import Flask, Response, render_template
import pipeline, graficos

app = Flask(__name__)
app.config["TEMPLATES_AUTO_RELOAD"] = True

def tabela(df):
    return df.to_html(classes="tabela", border=0, float_format=lambda v: f"{v:.2f}", na_rep="vazio")

@app.route("/")
def tratamento():
    bruto, df, etapas, _, erro = pipeline.executar()
    nota = sum(e["pontos"] for e in etapas if e["estado"] == "ok")
    return render_template("index.html", pagina="tratamento", etapas=etapas, nota=nota, erro=erro,
                           bruto=len(bruto), atual=len(df))

@app.route("/analise")
def analise():
    _, df, etapas, ind, erro = pipeline.executar()
    if etapas[3]["estado"] != "ok":
        return render_template("index.html", pagina="analise", bloqueado=True, erro=erro)
    kpis = [("Registros", len(df)), ("Máquinas", df["maquina"].nunique()),
            ("Temperatura média", f"{df['temperatura'].mean():.1f} °C"),
            ("Alertas", int((df["status"] == "alerta").sum())),
            ("Falhas", int((df["status"] == "falha").sum()))]
    tabelas = []
    if ind:
        tabelas = [("Estatísticas descritivas", tabela(ind["resumo"])),
                   ("Média por máquina", tabela(ind["por_maquina"])),
                   ("Taxa de falha (%)", tabela(ind["taxa_falha"].to_frame("falha %")))]
    return render_template("index.html", pagina="analise", kpis=kpis, tabelas=tabelas,
                           graficos=graficos.gerar(df, ind), parcial=etapas[7]["estado"] != "ok", erro=erro)

@app.route("/dados")
def dados():
    bruto, df, _, _, erro = pipeline.executar()
    vazios = (len(bruto) - bruto.count()).to_frame("células vazias")
    return render_template("index.html", pagina="dados", erro=erro,
                           tabelas=[("Vazios na base original", tabela(vazios)),
                                    ("Base original (20 linhas)", tabela(bruto.head(20))),
                                    ("Base no estágio atual (20 linhas)", tabela(df.head(20)))])

@app.route("/baixar")
def baixar():
    df = pipeline.executar()[1]
    return Response(df.to_csv(index=False), mimetype="text/csv",
                    headers={"Content-Disposition": "attachment; filename=sensores_tratados.csv"})

if __name__ == "__main__":
    app.run(debug=False, threaded=False, port=5000)
