# Trilha prática de Machine Learning — Unidades 1 a 4

Este roteiro foi montado a partir dos 12 PDFs que estão nas pastas unidade 1, unidade 2, unidade 3 e unidade 4. A sequência respeita a ordem da sua disciplina e termina com um projeto treinado, avaliado e salvo.

## Como vamos estudar

A meta é aprender a tomar decisões e explicar o que o modelo está fazendo, não só copiar código. Cada semana terá quatro partes:

1. **Entender:** ler os trechos indicados dos PDFs e anotar dúvidas.
2. **Assistir:** ver uma aula curta ou um trecho da trilha de vídeo.
3. **Fazer:** executar o laboratório, alterar algo e observar o resultado.
4. **Explicar:** responder com suas palavras o que fez, por que fez e como avaliou.

Carga sugerida: **10 semanas, 5 a 7 horas por semana**. Se você tiver menos tempo, fazemos uma semana por vez, sem pular etapas. Se ainda não programa em Python, use o guia para iniciantes em aulas/GUIA_DE_ESTUDO.md antes dos laboratórios.

O projeto prático principal será uma **IA clássica de Machine Learning para classificar a sobrevivência de passageiros do Titanic**. Vamos comparar Naive Bayes, kNN e uma rede neural MLP; limpar e transformar dados; escolher parâmetros sem vazar informação do teste; avaliar o resultado; e salvar o modelo para fazer previsões novas. Na Unidade 3 também repetiremos o desafio do PDF de kNN com o conjunto Wine. Na Unidade 4 faremos agrupamento de passageiros sem usar o rótulo de sobrevivência para criar os grupos.

> Aqui, “IA” significa um modelo de aprendizado de máquina que aprende padrões de uma base e estima uma resposta para novos exemplos. Não é um chatbot nem uma IA geral.

## Seu começo: concluir o curso que você já iniciou

Vamos usar o curso da Programação Dinâmica como sua primeira trilha. Termine as 14 aulas na ordem em que aparecem no site. Na sequência, continue pelo cronograma de 10 semanas deste plano, que aprofunda os PDFs das Unidades 1 a 4 e usa os laboratórios que já estão prontos.

O curso informa que tem 14 aulas e cerca de 14 horas de vídeo, e recomenda noções de Python. Como você está começando, não precisa abandonar o curso: faça as aulas conceituais normalmente e use o guia da pasta aulas/GUIA_DE_ESTUDO.md para revisar Python antes das partes com mais código. As aulas longas podem ser divididas em blocos de 25 a 40 minutos.

**Em cada vídeo:** assista a um trecho, pause, escreva a ideia com suas palavras, execute o código na sua cópia e mude uma coisa pequena. Anote o resultado e qualquer erro. Salve o caderno de cada aula dentro de aulas/. O arquivo aulas/aula1.ipynb já existe; mantenha-o e continue com novos arquivos sem apagar o que você já fez.

### Quando precisar revisar Python

Antes de avançar numa parte de código, confira se você consegue:

- executar uma célula e ler o resultado;
- reconhecer texto, números, listas e colunas de uma tabela;
- entender if, for e uma função simples;
- importar uma biblioteca e localizar a linha indicada numa mensagem de erro.

Se ainda não conseguir algum item, pratique pelo guia em aulas/GUIA_DE_ESTUDO.md e depois retome o vídeo. Não é preciso estudar Python inteiro antes de aprender Machine Learning.

### Onde praticar

- **aulas/**: suas cópias dos exemplos, anotações e pequenas alterações feitas enquanto acompanha os vídeos.
- **machine_learning_pratico/**: exercícios guiados deste plano, com dados de Titanic e Wine. O arquivo machine_learning_pratico/README.md explica a ordem e como executar cada laboratório.
- **[Google Colab](https://colab.research.google.com/)**: alternativa para abrir e executar arquivos .ipynb no navegador se o Jupyter local ainda não estiver configurado. Ao terminar, baixe o caderno e salve-o em aulas/.

Depois de terminar o último vídeo, comece a Semana 1 do cronograma abaixo. Se já tiver visto algum conteúdo, não precisa assistir de novo: faça a prática correspondente e use o vídeo apenas para revisar uma dúvida.
## Aulas em vídeo

### Trilha-base gratuita

O curso [Introdução ao Aprendizado de Máquina — Programação Dinâmica](https://pgdinamica.com/cursos/introducao-ao-aprendizado-de-maquina/) tem 14 aulas gratuitas, do conceito aos primeiros modelos e a um projeto com Scikit-learn. Siga as 14 aulas em ordem como sua primeira trilha; depois use as indicações do cronograma abaixo apenas como revisão.

Se Python ainda é novidade, consulte também o [Python 3 — Mundo 1, do Curso em Vídeo](https://www.cursoemvideo.com/curso/python-3-mundo-1/) e faça os exercícios do guia para iniciantes em paralelo com as primeiras aulas. Foque em variáveis, tipos, condições, repetições, listas, funções e leitura de erros. Não precisa dominar Python inteiro antes de começar.

### Vídeos curtos ligados à sua ementa

Os vídeos abaixo aparecem nos links ou nas seções “Saiba mais” dos próprios PDFs. Os títulos abaixo foram transcritos da sua ementa.

**Unidade 1**

- [Tipos de aprendizado](https://www.youtube.com/watch?v=YuUIxpCA-EQ)
- [Tipos de amostras](https://www.youtube.com/watch?v=9qNnRo8pwzE)
- [O que são problemas de classificação e de regressão?](https://www.youtube.com/watch?v=5u8yNEN5arQ)
- [O que é aprendizado por reforço](https://www.youtube.com/watch?v=rDIocV_r9Xk)
- [Pré-processamento de variáveis preditoras — aula da USP](https://www.youtube.com/watch?v=AD4sfopB-Uk)

**Unidade 2**

- [Probabilidade condicional e teorema de Bayes](https://www.youtube.com/watch?v=885a44XKDqM)
- [Classificador do algoritmo Naive Bayes](https://www.youtube.com/watch?v=npl1uz8CMMY)
- [Perceptrons de múltiplas camadas: teoria e prática](https://www.youtube.com/watch?v=JyGGMyR3x5I)

**Unidade 3**

- [kNN: exemplo completo com Scikit-learn](https://www.youtube.com/watch?v=zvmbB3315Ko)
- [Validação cruzada: conceito e implementação](https://www.youtube.com/watch?v=Efb2fYN8xR0)

**Unidade 4**

- [Algoritmo k-means: teoria e prática em Python](https://www.youtube.com/watch?v=njRYKzRKBPY)
- [Como tratar dados ausentes com Pandas](https://www.youtube.com/watch?v=Zd5tdVRqESk)
- [Matriz de confusão](https://www.youtube.com/watch?v=ROM_i0orpNM)
- [What-If: testar e comparar modelos](https://www.youtube.com/watch?v=DwRIbCvvqVE)

O PDF da Unidade 4 também sugere [agrupamento hierárquico](https://www.youtube.com/watch?v=Nf-vaOIQA3E), que veremos como comparação depois de compreender k-means.

---

# Cronograma

## Semanas 1 e 2 — Unidade 1: fundamentos e dados

### Semana 1 — Introdução e tipos de aprendizagem

**Leia:** Unidade 1, “Introdução à aprendizagem de máquina” e “Abordagens de aprendizagem de máquina e principais tarefas”.

**Aprenda a distinguir:**

- Aprendizado supervisionado: exemplos vêm com a resposta correta.
- Não supervisionado: não há resposta; procuramos estrutura ou grupos.
- Semissupervisionado: poucos exemplos têm rótulos e muitos não.
- Por reforço: um agente escolhe ações e recebe recompensas ou penalidades.
- Classificação: prevê uma categoria, como fraude/não fraude.
- Regressão: prevê um número, como preço.
- Agrupamento: descobre grupos sem conhecer previamente as classes.

**Vídeos:** trilha-base, aulas 1 a 3; “Tipos de aprendizado”; “Classificação e regressão”.

**Prática curta:** para cada cenário abaixo, escreva qual é a entrada, se existe rótulo e qual tarefa faz sentido:

1. Histórico de clientes com a coluna “cancelou” → classificar cancelamento.
2. Preço de imóveis e características → prever um número, regressão.
3. Compras sem categorias → procurar perfis, agrupamento.
4. Um agente de jogo recebe pontos por ações → aprendizado por reforço.

**Entregável:** uma página com quatro exemplos e a justificativa do tipo de aprendizado.

### Semana 2 — Pré-processamento

**Leia:** Unidade 1, “Pré-processamento de dados”.

**Aprenda:** limpeza, integração, redução, transformação e discretização; tipos de variáveis; valores ausentes; duplicatas; ruído; codificação de categorias; escala e padronização.

**Vídeos:** aula da USP sobre pré-processamento e, na trilha-base, aulas 9 e 10.

**Prática:** execute **machine_learning_pratico/01_diagnostico_dados.py** e depois **machine_learning_pratico/06_aula_pre_processamento.py**. Inspecione tipos, valores ausentes, duplicatas, distribuição do alvo e valores extremos de tarifa. Não apague valores extremos automaticamente: primeiro descreva o que encontrou e por que o tratamento faria sentido.

**Entregável:** uma tabela de qualidade dos dados com “problema”, “evidência” e “tratamento escolhido”.

**Critério para avançar:** conseguir dizer quais colunas são previsores, qual coluna é a resposta e por que limpeza e escala podem alterar um modelo.

---

## Semanas 3 e 4 — Unidade 2: Naive Bayes e MLP

A Unidade 2 repete o PDF “Abordagens de aprendizagem de máquina e principais tarefas” da Unidade 1. Use-o como revisão rápida; o estudo novo desta unidade está em Bayes e MLP.

### Semana 3 — Classificador Naive Bayes

**Leia:** Unidade 2, “Aprendizagem supervisionada: técnica Bayesiana”.

**Aprenda:** probabilidade a priori, probabilidade condicional, evidência, regra de Bayes e a hipótese de independência “ingênua” entre atributos. Naive Bayes prevê uma classe usando probabilidades; não é um algoritmo de regressão.

**Vídeos:** “Probabilidade condicional” e “Classificador do algoritmo Naive Bayes”; trilha-base, aulas 4 e 5 (primeiros passos com Scikit-learn e introdução a SVM).

**Prática:** no script **02_treinar_e_avaliar.py**, localize o **GaussianNB**. Compare a previsão e as probabilidades do modelo com a proporção de sobreviventes na base. Observe também onde a hipótese de independência entre atributos pode ser simplificadora.

**Exercício:** explique o resultado de um classificador em termos de “o que ele aprendeu dos exemplos”, sem dizer que ele entende os passageiros.

### Semana 4 — Rede neural perceptron multicamadas

**Leia:** Unidade 2, “Aprendizagem supervisionada: aplicação da perceptron multicamadas”.

**Aprenda:** entradas, pesos, viés, camadas, função de ativação, erro, otimização, épocas, taxa de aprendizagem, hiperparâmetros e sinais de sobreajuste. Uma MLP pode fazer classificação ou regressão; neste projeto usaremos classificação.

**Vídeo:** aula prática de perceptrons multicamadas. Na trilha-base, veja a aula 14 sobre causas de modelos ruins.

**Prática:** no script principal, altere uma configuração da MLP por vez — número/tamanho das camadas ou **alpha** — e compare as pontuações da validação cruzada. Não escolha uma configuração só porque ficou melhor no conjunto de teste.

**Entregável:** uma tabela com configurações, métrica média na validação e uma frase interpretando o resultado.

---

## Semanas 5 a 7 — Unidade 3: kNN, treinamento e avaliação

### Semana 5 — kNN e efeito da escala

**Leia:** Unidade 3, “Aprendizagem supervisionada: aplicação do kNN”.

**Aprenda:** vizinhos mais próximos, distância, escolha de **k**, diferença entre classificador e regressor, e por que variáveis de escalas diferentes distorcem distâncias.

**Vídeos:** “kNN: exemplo completo” e trilha-base, aula 7.

**Prática:** execute **03_knn_vinhos.py**. Compare kNN sem escala com kNN em uma Pipeline com **StandardScaler**. Depois teste alguns valores de **k**, mantendo a divisão treino/teste igual.

**Pergunta de revisão:** o que poderia acontecer se uma variável variasse de 0 a 1 e outra de 0 a 100 mil?

### Semana 6 — Treinamento, amostragem e métricas

**Leia:** Unidade 3, “Treinamento para aprendizagem de máquina”.

**Aprenda:** treino, validação e teste; holdout; validação cruzada; estratificação; matriz de confusão; acurácia; precisão; recall/sensibilidade; F1; ROC e AUC. Não existe uma única métrica correta para todo objetivo.

**Vídeos:** aula de validação cruzada; trilha-base, aulas 6 e 11.

**Prática:** acompanhe o **GridSearchCV** no script **02_treinar_e_avaliar.py**. O conjunto de teste só entra no fim. Escreva como a escolha da métrica mudaria se fosse mais importante recuperar o máximo de sobreviventes ou evitar falsos alarmes.

**Entregável:** interpretação dos quatro quadrantes da matriz de confusão e das métricas do classificador.

### Semana 7 — Do problema ao modelo

**Leia:** Unidade 3, “Resolução de problemas da descrição à predição: gerar e avaliar modelos”.

**Aprenda:** preparar dados, estabelecer baseline, pipeline, validação cruzada, ajuste de hiperparâmetros e prevenção de vazamento de dados. Imputação e escala precisam ser aprendidas dentro de cada divisão de treino; por isso estarão dentro da Pipeline.

**Vídeos:** trilha-base, aulas 8 e 12.

**Prática:** altere o conjunto de parâmetros no **02_treinar_e_avaliar.py**. Compare Naive Bayes, kNN e MLP pela média de AUC da validação cruzada. Só depois veja o desempenho final no teste.

**Entregável:** escolha do modelo e justificativa com dados, métrica e limitação.

---

## Semanas 8 a 10 — Unidade 4: qualidade, agrupamento e escolhas

### Semana 8 — Qualidade de dados

**Leia:** Unidade 4, “Qualidade de dados em aprendizado de máquina”.

**Aprenda:** dados faltantes, ruído, outliers, duplicatas, tipos de atributo, imputação e remoção justificada. Tratar não é sinônimo de apagar; cada decisão precisa de uma razão.

**Vídeo:** “Como tratar dados ausentes com Pandas”.

**Prática:** revise a tabela de qualidade da Semana 2 e compare com os tratamentos dentro da Pipeline: mediana para colunas numéricas, categoria mais frequente para colunas categóricas, padronização e codificação one-hot.

### Semana 9 — Agrupamento com k-means

**Leia:** Unidade 4, “Aprendizagem não supervisionada: agrupamento”.

**Aprenda:** centróide, atribuição a grupos, atualização de centróides, inicialização, escolha de **k**, inércia/cotovelo e silhueta. K-means encontra grupos por distância; depende de escala e pode encontrar divisões que não correspondem a categorias reais.

**Vídeo:** aula de k-means em Python. Depois, se quiser comparar, veja o vídeo sobre agrupamento hierárquico.

**Prática:** execute **04_agrupamento_passageiros.py**. Compare silhueta para vários **k**; inspecione perfis dos grupos. O algoritmo não recebe a coluna **survived**. A proporção de sobreviventes pode ser observada depois apenas para descrever os grupos, não para treinar o agrupamento.

**Entregável:** quantos grupos escolheu, qual evidência usou e o que cada grupo parece representar.

### Semana 10 — Justificar as escolhas e concluir o projeto

**Leia:** Unidade 4, “Resolução de problemas da descrição à predição: justificar escolhas”.

**Aprenda:** como dados, dimensão, escala, forma do problema e custo de erro influenciam a escolha; ROC/AUC; interpretação de falsos positivos e falsos negativos.

**Vídeos:** aula 13 da trilha-base (AutoML com PyCaret), matriz de confusão e What-If.

**Prática final:**

1. Execute o diagnóstico.
2. Treine e ajuste os modelos apenas no conjunto de treino.
3. Compare com validação cruzada.
4. Abra o resultado final no conjunto de teste.
5. Salve e carregue o modelo.
6. Faça uma previsão de um passageiro fictício.
7. Escreva um relatório curto: problema, dados, preparação, comparação, métrica, decisão e limitações.

**Concluído quando:** você consegue explicar o fluxo inteiro e reproduzi-lo mudando uma escolha sem misturar treino e teste.

---

# Projeto prático

O laboratório e a ordem de execução estão em **machine_learning_pratico/README.md**. Os exercícios estão organizados pelas quatro unidades:

| Unidade | Laboratórios principais |
|---|---|
| 1 — Fundamentos e dados | **00_aula_01_tipos_de_problema.py**, **01_diagnostico_dados.py**, **06_aula_pre_processamento.py** |
| 2 — Bayes e MLP | **07_aula_bayes_titanic.py**, **08_aula_mlp.py**, **09_aula_ajuste_mlp.py** |
| 3 — kNN e avaliação | **03_knn_vinhos.py**, **10_aula_validacao_metricas.py**, **02_treinar_e_avaliar.py** |
| 4 — Agrupamento e inferência | **04_agrupamento_passageiros.py**, **11_aula_roc_limiar.py**, **05_prever_exemplo.py** |

O laboratório integrado compara Naive Bayes, kNN e MLP, ajusta parâmetros por validação cruzada, avalia o teste reservado, salva a Pipeline completa e permite carregar o modelo para novas previsões. Ao concluir, faça **machine_learning_pratico/DESAFIO_FINAL.md** para revisar as quatro unidades.

## Registro de aprendizagem

Use **machine_learning_pratico/DIARIO_DE_ESTUDO.md** para marcar sessões, anotar erros e guardar explicações suas. Eu posso continuar a partir desses arquivos e dos PDFs presentes nesta pasta; cada aula prática pode terminar com um exercício curto e correção guiada.

## Fontes técnicas de consulta

- [Scikit-learn: primeiros passos](https://scikit-learn.org/stable/getting_started.html)
- [Pré-processamento](https://scikit-learn.org/stable/modules/preprocessing.html)
- [Pipelines e transformadores compostos](https://scikit-learn.org/stable/modules/compose.html)
- [Armadilhas comuns e vazamento de dados](https://scikit-learn.org/stable/common_pitfalls.html)
- [Métricas e avaliação de modelos](https://scikit-learn.org/stable/modules/model_evaluation.html)
- [Ajuste de hiperparâmetros com GridSearchCV](https://scikit-learn.org/stable/modules/grid_search.html)
- [Agrupamento e avaliação de clustering](https://scikit-learn.org/stable/modules/clustering.html)

# Continuação: ampliar para Ciência de Dados e IA

O curso de vídeo e as quatro unidades formam uma boa primeira etapa de Machine Learning. Para construir uma formação mais ampla, avance por estas etapas com calma. Um currículo universitário de Ciência de Dados também combina programação, matemática, estatística, algoritmos e aprendizado de máquina; este roteiro de autoestudo ajuda a estudar esses assuntos, mas não concede diploma de graduação.

## Etapa 1 — Fortalecer a base

**Estude:** Python com funções, arquivos, módulos e depuração; SQL para buscar, filtrar, agrupar e combinar tabelas; estatística descritiva; probabilidade; álgebra com vetores e matrizes; e a intuição de derivadas e otimização.

**Pratique:** escolha uma tabela simples, faça perguntas com SQL ou Pandas, calcule medidas como média e mediana e produza um gráfico. Tente prever a resposta antes de executar o código.

**Avance quando conseguir:** abrir uma base, entender suas linhas e colunas, fazer uma consulta ou transformação simples e explicar o resultado sem depender de copiar cada comando.

## Etapa 2 — Análise de dados e comunicação

**Estude:** limpeza de dados, análise exploratória, visualização, amostragem, incerteza, testes de hipótese e a diferença entre correlação e causalidade.

**Projeto:** use uma base pública para responder uma pergunta concreta. Entregue um notebook limpo, três gráficos úteis e um resumo de uma página que diga o que os dados mostram, o que não permitem concluir e quais limitações existem.

**Avance quando conseguir:** contar a história dos dados para outra pessoa e apontar de onde veio cada conclusão.

## Etapa 3 — Machine Learning além do primeiro curso

**Estude:** regressão linear e logística, árvores de decisão, florestas aleatórias e boosting; depois, engenharia de atributos, classes desbalanceadas, regularização, validação cruzada, ajuste de parâmetros, calibração e interpretação de erros.

**Projeto:** defina uma previsão, crie uma solução de referência simples, compare pelo menos três abordagens com a mesma divisão dos dados, escolha uma métrica coerente e examine exemplos que o modelo errou. Registre limitações e evite escolher o modelo pelo resultado do conjunto de teste.

**Avance quando conseguir:** explicar por que escolheu aquela métrica e aquele modelo, e reproduzir a avaliação sem misturar treino, validação e teste.

## Etapa 4 — Deep Learning e uma especialização em IA

Comece esta etapa depois de ganhar segurança com Python e Machine Learning clássico. Aprenda tensores, conjuntos de dados e carregadores, camadas, função de perda, gradientes, otimização e o ciclo de treino e validação usando PyTorch.

**Primeiro projeto:** treine uma rede pequena para classificar imagens ou textos; compare com uma solução simples e explique onde cada uma falha.

Depois escolha **uma** área para aprofundar, sem tentar aprender tudo de uma vez:

- **Linguagem e modelos de texto:** tokenização, embeddings, Transformers, busca em documentos, avaliação de respostas e limites de modelos de linguagem.
- **Visão computacional:** imagens, convoluções, classificação e detecção.
- **Séries temporais:** previsões no tempo, sazonalidade e validação respeitando a ordem cronológica.
- **Sistemas de recomendação ou aprendizado por reforço:** escolha uma área quando surgir um problema que peça essas técnicas.

O curso de PyTorch começa pelo fluxo completo de dados, modelo, otimização e salvamento. O curso de LLM da Hugging Face pede boa base de Python e recomenda estudar Deep Learning introdutório antes; por isso ele fica para depois, não como próximo passo imediato.

## Etapa 5 — Construir algo que outra pessoa consiga usar

Pegue um dos seus modelos e organize-o para outra pessoa executar: instruções claras, dados e fontes identificados, ambiente reproduzível, resultado esperado e limitações. Depois estude como disponibilizar uma demonstração simples e observar erros e mudanças nos dados de entrada.

Não precisa começar por nuvem, GPUs caras ou sistemas complexos. Primeiro faça o projeto funcionar de forma reproduzível no seu computador ou no Colab.

## Ética, cuidado e comunicação em todas as etapas

Em cada projeto, pergunte:

1. Os dados foram obtidos e podem ser usados para esse propósito?
2. Há dados pessoais ou grupos que podem ser prejudicados?
3. O modelo funciona pior para algum grupo ou tipo de exemplo?
4. A métrica representa o que realmente importa para a decisão?
5. Como você explicará a incerteza, os erros e os limites do resultado?

Privacidade, vieses e impactos sociais não são um módulo para deixar só no fim: fazem parte de definir o problema e avaliar uma solução.

## Portfólio de conclusão

Guarde três projetos bem explicados, em vez de muitos notebooks sem contexto:

1. **Análise:** uma pergunta respondida com consulta, gráficos e conclusão cuidadosa.
2. **Machine Learning:** comparação de modelos com avaliação correta e análise de erros.
3. **IA aplicada:** um modelo de Deep Learning ou linguagem, com exemplos de acertos, falhas, avaliação e limites.

Para cada projeto, inclua problema, origem dos dados, passos, decisões, resultados, limitações e como reproduzir. Saber explicar uma falha vale mais do que esconder um resultado ruim.

### Ritmo recomendado

Mantenha a carga de 5 a 7 horas por semana do plano inicial, se ela couber na sua rotina. Em uma sessão, faça uma parte pequena: revise, estude um conceito, pratique no caderno e escreva o que entendeu. Só passe ao próximo assunto quando conseguir reproduzir a prática e explicar a ideia com suas palavras.

### Leituras e cursos para as próximas etapas

- [Currículo de Ciência da Computação, Economia e Ciência de Dados do MIT](https://www.eecs.mit.edu/academics/undergraduate-programs/curriculum/6-14-computer-science-economics-and-data-science/) — referência para ver como programação, matemática, estatística, algoritmos e dados se conectam.
- [Ética da computação e IA no MIT](https://computing.mit.edu/computing-ai-education/common-ground/common-ground-subjects/) — vieses, privacidade e impactos sociais.
- [PyTorch: guia básico passo a passo](https://docs.pytorch.org/tutorials/beginner/basics/intro.html) — usar depois de se sentir confortável com Python e os conceitos iniciais de Deep Learning.
- [Curso de LLMs da Hugging Face](https://huggingface.co/learn/llm-course/chapter1/1) — opção posterior para linguagem e modelos de texto; exige uma boa base de Python.