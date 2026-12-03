<!-- Instruções concisas para agentes AI que trabalham neste repositório -->
# Copilot instructions — EDA Projeto

Resumo rápido
- Projeto pequeno de Análise Exploratória de Dados (EDA).
- Dados sintéticos: `geradados.py` gera `data/raw/dados.csv` (n = 500).
- Pipeline principal: `main.py` usa o pacote `eda` com módulos `limpeza`, `analise` e `visualizacao`.

Arquitetura e fluxos principais
- `geradados.py` -> gera `data/raw/dados.csv` (entrada). Exemplo: `python geradados.py`.
- `main.py` -> orquestra pipeline: carrega, trata ausentes, trata outliers, normaliza, analisa e plota. Exemplo: `python main.py`.
- Funções importantes:
  - `eda.limpeza.carregar_dados(caminho)` — leitura CSV.
  - `eda.limpeza.tratar_valores_ausentes(df)` — `SimpleImputer(median/most_frequent)` em num/cat.
  - `eda.limpeza.tratar_outliers(df)` — clipping por IQR (1.5×IQR).
  - `eda.limpeza.normalizar_dados(df)` — `StandardScaler` aplicado a colunas numéricas.
  - `eda.analise.resumo_estatistico(df)` e `eda.analise.correlacao(df)` — estatísticas e matriz de correlação.
  - `eda.visualizacao.plot_histogramas(df)` e `plot_correlacao(df)` — usam `matplotlib`/`seaborn` e chamam `plt.show()` (bloqueante).

Dependências e ambiente
- `requirements.txt` está vazio; dependências detectadas no código:
  - `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `seaborn`
- Instalação rápida (exemplo):

```
pip install pandas numpy scikit-learn matplotlib seaborn
```

Padrões e convenções específicas deste projeto
- Imputação: números → `median`; categorias → `most_frequent` (ver `tratar_valores_ausentes`).
- Outliers: não removemos linhas; usamos `np.clip` para limitar valores (preserva shape do dataset).
- Normalização: aplica `StandardScaler` a todas as colunas numéricas antes da análise e plots.
- Saída tratada: `data/processed/dados_tratados.csv` (gravado por `main.py`).

Integrações e pontos de atenção
- Visualizações chamam `plt.show()` — não geram arquivos automaticamente; para execução não-interativa (CI), substituir por `plt.savefig()` ou desabilitar `show()`.
- Caminhos são relativos ao workspace (ex.: `data/raw/dados.csv`). Mantenha esses caminhos quando gerar/ler dados.
- `requirements.txt` precisa ser preenchido se você for preparar um ambiente reproduzível.

Sugestões rápidas para agentes AI
- Ao alterar funções em `eda/limpeza.py`, preserve a API: entrada `DataFrame`, saída `DataFrame` com mesmo índice.
- Para adicionar testes: crie um pequeno conjunto em `tests/` que verifique `carregar_dados`, imputação (ausentes), clipping e normalização.
- Ao automatizar execução de plots, detecte ambiente headless (ex.: `if 'DISPLAY' not in os.environ`) e use `Agg` backend ou `savefig()`.

Referências (arquivos-chave)
- `geradados.py` — geração de dados sintéticos
- `main.py` — orquestrador do pipeline
- `eda/limpeza.py`, `eda/analise.py`, `eda/visualizacao.py` — implementações principais

Se algo estiver incompleto ou se você preferir instruções em inglês, diga e eu ajusto.
