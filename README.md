# Fundamentos de Inteligência Artificial e Análise de Dados

Atividades do curso do **SENAI São Paulo** (Escola SENAI "Roberto Simonsen"), com 40 horas, realizado de 18/11/2026 a 11/12/2026.

**Autores:** Danilo Andrade Santos e Victor Silva Souza

## Atividades

| Pasta | Conteúdo |
|---|---|
| [01 · Introdução ao Python](01-introducao-python/) | Entrada e saída, condicionais, laços e tratamento de exceções |
| [02 · Fundamentos de IA](02-fundamentos-ia/) | Conceitos de IA, paradigmas de aprendizado e primeira árvore de decisão |
| [03 · Engenharia de prompt](03-engenharia-de-prompt/) | Anatomia de um prompt, few-shot, encadeamento, riscos e testes |
| [04 · Análise exploratória](04-analise-exploratoria/) | Vazios, duplicatas e padronização de dados de sensores |
| [05 · Tratamento de sensores](05-tratamento-de-sensores/) | Limpeza com pandas e gráficos com Matplotlib |
| [06 · Chatbot com GPT](06-chatbot-gpt/) | Chatbot com a API da OpenAI e histórico de conversa |
| [07 · Machine learning em torno CNC](07-machine-learning-torno-cnc/) | Classificação do estado da máquina (OK, alerta, quebra) |
| [08 · Projeto final: Monitor de Máquinas](08-projeto-final-monitor-maquinas/) | Painel em Flask com 9 etapas de tratamento e análise |

## Tecnologias

Python, pandas, NumPy, Matplotlib, Seaborn, scikit-learn, Flask, API da OpenAI e Google Colab.

## Como executar

```bash
pip install -r requirements.txt
```

- **Notebooks (`.ipynb`)** foram feitos no Google Colab. Envie o `.csv` da pasta quando o notebook precisar.
- **Atividade 02** é um `.py` exportado do Colab; rode no Colab ou em um notebook.
- **Atividade 05:** entre na pasta e rode `python main.py`.
- **Atividade 06:** crie o segredo `OPENAI_API_KEY` no Colab. Nenhuma chave fica no repositório.
- **Projeto final:** entre na pasta, rode `python app.py` e abra http://127.0.0.1:5000

## Certificado

Certificado de Danilo Andrade Santos ([PDF](certificado/certificado_fundamentos_ia_analise_de_dados.pdf)). O número do documento pessoal foi ocultado.

![Certificado do curso](certificado/certificado.png)
