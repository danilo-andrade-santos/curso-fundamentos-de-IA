# Projeto Final Integrador: Monitor de Máquinas
Fundamentos de IA e Análise de Dados

## Problema
Uma fábrica monitora quatro máquinas (M01 a M04) com sensores de temperatura, vibração e corrente.
A base chega com vazios, repetições, grafias diferentes, datas em dois formatos e leituras impossíveis.
Sem tratamento, a equipe de manutenção pode agir na máquina errada.

## Objetivos e resultados esperados
Diagnosticar, tratar e preparar os dados; analisar padrões e anomalias; comunicar conclusões.
Ao final: 9 etapas aprovadas, CSV tratado, painel com indicadores e gráficos, e um relatório curto.

## Instalação e execução (Python 3.10 ou superior)
    python -m venv .venv
    .venv\Scripts\activate          (Windows)
    source .venv/bin/activate       (Linux/macOS)
    pip install -r requirements.txt
    python app.py
Abra http://127.0.0.1:5000

## Como fazer a atividade
1. Edite somente `atividades.py`, substituindo as lacunas.
2. Salve e atualize o navegador. A etapa mostra: pendente, erro, revisar ou ok.
3. A etapa seguinte só é liberada quando a anterior estiver ok.
4. A página Análise abre após a etapa 4. Observe os gráficos antes e depois da etapa 5.

## Dicionário de dados
id, data_hora, maquina (M01 a M04), turno (manha, tarde, noite), temperatura (°C),
vibracao (mm/s), corrente (A), status (ok, alerta, falha).

## Arquivos
app.py (servidor), pipeline.py (execução e correção), graficos.py, atividades.py (aluno),
templates/index.html, static/style.css, dados/sensores.csv

## Entrega e avaliação (100 pontos automáticos + relatório)
Entregue `atividades.py`, o CSV tratado e um relatório de uma página respondendo:
1. Quais problemas você encontrou e como decidiu tratá-los?
2. Que máquina inspecionar primeiro? A diferença entre elas é suficiente para decidir? Use um indicador e um gráfico.
3. Vibrações como 3,5 e 8,8 foram descartadas pela ficha técnica. Poderiam ser anomalias reais? Como verificar?
4. Por que o turno registrado às vezes contradiz o horário? Que cuidado isso exige na coleta?
5. Preencher vazios com a mediana tem quais riscos?
6. Correlação entre dois sensores prova que um causa o outro?
