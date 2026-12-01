# Laboratório prático de Machine Learning

Este projeto acompanha os PDFs das Unidades 1 a 4. Primeiro diagnosticamos e preparamos dados; depois estudamos Bayes, MLP e kNN; então comparamos modelos com validação e métricas; por fim agrupamos passageiros e usamos o modelo salvo para prever um exemplo.

## Preparar o ambiente no Windows

Abra o PowerShell nesta pasta e execute:

~~~powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
~~~

Se o comando `py` não existir, instale Python 3 ou use Google Colab. Os scripts são arquivos Python simples: execute um por vez, leia os comentários e altere uma configuração por execução.

## Ordem de estudo e prática

### Unidade 1 — fundamentos e preparo de dados

~~~powershell
python 00_aula_01_tipos_de_problema.py
python 01_diagnostico_dados.py
python 06_aula_pre_processamento.py
~~~

Separe entradas X e resposta y; identifique ausências, duplicatas e valores extremos; depois observe imputação, escala e codificação. A preparação aprende suas regras no treino e aplica as mesmas regras ao teste.

### Unidade 2 — Bayes e redes neurais

~~~powershell
python 07_aula_bayes_titanic.py
python 08_aula_mlp.py
python 09_aula_ajuste_mlp.py
~~~

Compare a frequência observada com a regra de Bayes. Depois treine uma MLP simples, ajuste camadas e regularização por validação cruzada e veja como otimizar recall altera precisão e AUC.

### Unidade 3 — kNN, treino e avaliação

~~~powershell
python 03_knn_vinhos.py
python 10_aula_validacao_metricas.py
python 02_treinar_e_avaliar.py
~~~

Veja o efeito de padronizar variáveis no kNN. Interprete acurácia, precisão, recall, F1 e matriz de confusão. O script integrado compara Naive Bayes, kNN e MLP, usa validação cruzada para ajustar hiperparâmetros, avalia o teste reservado e salva a melhor Pipeline.

### Unidade 4 — agrupamento e aplicação

~~~powershell
python 04_agrupamento_passageiros.py
python 11_aula_roc_limiar.py
python 05_prever_exemplo.py
~~~

O k-means não recebe o rótulo de sobrevivência. Comparamos inércia e silhueta, descrevemos os grupos, escolhemos um limiar na validação para discutir precisão/recall e depois carregamos a Pipeline salva para prever um passageiro novo.

## Dados e artefatos

A primeira execução baixa a base didática do Titanic e guarda uma cópia em `data/titanic.csv`. Depois o laboratório reutiliza o arquivo local. A primeira execução requer internet. A fonte está no repositório [seaborn-data](https://github.com/mwaskom/seaborn-data/blob/master/titanic.csv).

Os modelos treinados ficam em `artefatos/`. `modelo_titanic.joblib` é a melhor configuração escolhida pela busca integrada; os outros arquivos guardam os exercícios individuais de MLP.

## Desafio final

Ao concluir as quatro unidades, faça o [desafio final](DESAFIO_FINAL.md) e registre suas respostas no diário.

## Limites

A base é pequena e histórica. Os resultados descrevem as divisões didáticas usadas neste laboratório, não garantem desempenho em outras populações ou épocas. Uma previsão de sobrevivência não é uma explicação causal.
