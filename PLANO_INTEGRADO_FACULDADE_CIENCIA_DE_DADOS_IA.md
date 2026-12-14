# Seu roteiro principal: Faculdade, Ciência de Dados e IA

Este é o roteiro principal. Siga uma etapa de cada vez; você não precisa escolher entre vários planos nem abrir todas as pastas hoje. Ele organiza o curso em vídeo que você já começou, o material da pasta `Faculdade` e as práticas deste repositório. A ordem começa com programação e dados, avança para análise e bancos de dados, e só depois chega a Machine Learning e IA.

O plano complementa as disciplinas da faculdade. Você não precisa estudar todos os arquivos de uma vez nem dominar matemática antes de começar a praticar.

### Como usar este roteiro

Leia apenas a seção da etapa em que você está. Cada etapa diz **o que abrir**, **o que aprender**, **qual exercício fazer** e **como saber se pode avançar**. Termine a prática e confira o critério antes de passar à próxima. A Etapa 8 é um apoio de matemática: consulte-a quando algum conceito matemático aparecer, sem precisar terminar esse conteúdo todo antes de estudar os outros assuntos. Se ficar com dúvida, volte ao exemplo menor.

## AGORA — termine o curso de vídeo que já começou

Seu próximo passo é simples: continue **Introdução ao Aprendizado de Máquina — Programação Dinâmica** exatamente de onde parou e conclua as 14 aulas na ordem do curso. Não precisa apagar nem refazer suas anotações.

### O que fazer na próxima sessão

1. Abra o curso e retome o vídeo no ponto em que parou.
2. Assista por 25 a 40 minutos; se a aula for curta, termine-a.
3. Abra uma cópia sua em `aulas/` e execute o código em partes pequenas.
4. Mude uma coisa no exemplo e veja o que acontece.
5. Termine anotando: **o que aprendi**, **o que ainda não entendi** e **qual é minha próxima dúvida**.

O [guia dos vídeos](aulas/Explicações/GUIA_DE_ESTUDO.md) traz os exercícios específicos para cada uma das 14 aulas. Se o Python atrapalhar, pause o vídeo e use a revisão de Python desse guia; depois volte ao curso.

**Depois das 14 aulas:** volte aqui e comece a Etapa 1. Por enquanto, não precisa começar os outros materiais da faculdade em paralelo.

O [plano detalhado de Machine Learning](Plano_de_estudos_Machine_Learning.md) é um material de consulta para a Etapa 7. Você não precisa abri-lo agora; ele aprofunda os PDFs e os laboratórios quando chegar a hora.

### Em uma frase, qual é a ordem?

**Vídeos que você já começou → programação e dados básicos → SQL e análise de dados → preparação e comunicação → bancos de dados e estruturas de dados → Machine Learning → Deep Learning.**

Termos que aparecem no roteiro: **SQL** é uma linguagem para consultar bancos de dados; **análise exploratória** é investigar uma tabela antes de tirar conclusões; **pré-processamento** é corrigir e preparar os dados; **BI** reúne análises e painéis para apoiar decisões; **Machine Learning** treina modelos para encontrar padrões nos dados.

## Como estudar cada assunto

Quando começar as etapas seguintes, use este ciclo em cada sessão, mesmo quando estudar por PDF:

1. **Pergunte:** que problema este assunto resolve? Escreva uma pergunta simples.
2. **Estude um trecho curto:** leia algumas páginas ou assista a uma parte da aula. Não tente decorar tudo.
3. **Explique sem olhar:** feche o material e escreva duas ou três frases com suas palavras.
4. **Pratique:** execute o exemplo em um notebook ou script salvo dentro da pasta do projeto correspondente.
5. **Mude algo:** altere um dado, uma condição, uma consulta ou um gráfico e observe o que aconteceu.
6. **Registre:** anote o que entendeu, o que deu erro e qual é a próxima dúvida.

Ao pedir ajuda a uma IA, comece pedindo uma dica ou explicação por etapas. Depois tente escrever a solução e explique cada linha. Copiar um código que você ainda não consegue explicar não conta como assunto concluído.

### Ritmo semanal sugerido

Se couber na sua rotina, use cerca de **5 horas por semana**:

- duas sessões de 50 minutos para aula ou leitura;
- duas sessões de 50 minutos para exercícios de código;
- uma sessão de 90 minutos para projeto, revisão e registro.

Se tiver menos tempo, reduza o número de sessões. Mantenha a ordem e avance quando cumprir o critério de cada etapa, sem se cobrar por uma data fixa.

## Trilha de aprendizagem

### Etapa 1 — Terminar a introdução e firmar Python básico

**Use:** curso de vídeo em andamento; `aulas/Explicações/GUIA_DE_ESTUDO.md`; material de Python em `Faculdade/periodo 3/1 semestre/unidade 2/2 Variáveis e tipos de dados em Python/`.

**Aprenda:** variáveis, tipos, texto e números, listas, condições, repetições, funções, importação de bibliotecas, leitura de arquivos e como investigar uma mensagem de erro.

**Prática curta:** abra um notebook em `aulas/`, crie uma lista com alguns valores, calcule uma média, escreva uma função simples e mostre o resultado. Depois troque os valores e explique como a saída mudou.

**Avance quando conseguir:** executar e alterar um exemplo simples, localizar um erro básico e explicar o que uma função recebe e devolve.

### Etapa 2 — SQL e bancos de dados relacionais

**Use, nesta ordem:**

1. `Faculdade/periodo 2/Unidade 2 segundo periodo/1 Linguagem SQL (noções básicas)/`
2. `Faculdade/periodo 2/Unidade 2 segundo periodo/2 Linguagem SQL (Consultas)/`
3. `Faculdade/periodo 3/1 semestre/unidade 2/1 Fundamentos de programação com acesso a bancos de dados relacionais/`

Depois, complemente com os materiais sobre transações, administração e manutenção em `Faculdade/periodo 2/unidade 3 segundo periodo/`.

**Aprenda:** tabela, linha, coluna, chave, filtro (`WHERE`), ordenação, agrupamento (`GROUP BY`), junção (`JOIN`), inserção e atualização; depois, como um programa Python conversa com um banco e por que transações protegem alterações.

**Prática:** escreva consultas para responder perguntas sobre uma tabela pequena: quantos registros há, quais categorias existem, qual o total por categoria e como combinar duas tabelas. Faça a consulta primeiro e tente prever o resultado.

**Avance quando conseguir:** explicar de qual tabela vêm os dados de uma consulta, filtrar e agrupar registros e fazer uma junção simples sem copiar uma resposta pronta.

### Etapa 3 — Estatística descritiva, análise exploratória e gráficos

**Use:**

- `Faculdade/periodo 3/1 semestre/unidade 1/4 Estatística descritiva para ciência de dados/`
- `Faculdade/periodo 3/1 semestre/unidade 1/2 Analise exploratoria de dados 2/`
- `Faculdade/periodo 3/1 semestre/unidade 3/1 Construção e interpretação de gráficos/`
- `Faculdade/periodo 3/1 semestre/unidade 3/4 Data storytelling/`
- projeto de consumo de energia da Agência Nacional de Energia Elétrica dentro do material de estatística.

**Aprenda:** média, mediana, moda, quartis, amplitude, variância e desvio padrão; tipos de variável; distribuição; valores ausentes e extremos; gráficos; e a diferença entre um padrão nos dados e uma conclusão causal.

**Projeto 1 — Consumo de energia:** percorra os dados do projeto da ANEEL, confira as colunas, calcule algumas medidas, faça gráficos legíveis e escreva três observações. Para cada observação, indique o gráfico ou cálculo que a sustenta e o que os dados não permitem afirmar.

**Avance quando conseguir:** analisar uma tabela pequena, escolher uma medida e um gráfico adequados e explicar uma conclusão com suas limitações.

### Etapa 4 — Preparação de dados, Python com dados e comunicação

**Use:**

- `Faculdade/periodo 3/1 semestre/unidade 1/3 Pré-processamento de dados 3/`
- `Faculdade/periodo 3/1 semestre/unidade 1/1 desafio 1/`
- projeto de energia solar em `Faculdade/periodo 3/1 semestre/unidade 2/2 Variáveis e tipos de dados em Python/`
- materiais de dashboards, BI, visualização, normalização e comunicação das unidades 2, 3 e 4 do primeiro semestre do período 3.

**Aprenda:** dados ausentes e duplicados, tipos errados, padronização, transformação de colunas, tabelas e gráficos que respondem a uma pergunta. Antes de limpar algo, registre o problema encontrado e a decisão que tomou.

**Projeto 2 — EDA e pré-processamento:** faça uma análise exploratória de um dos conjuntos de dados da unidade 1. Produza um notebook organizado com pergunta, inspeção, limpeza justificada, três gráficos e um resumo. Em seguida, compare seus resultados com o desafio e o projeto de dashboard sobre violência no Brasil, observando como a escolha dos dados e dos gráficos muda a interpretação.

**Prática de comunicação:** use o material de Data Storytelling e dashboards para transformar uma análise em uma história curta: pergunta, evidência, conclusão e limitação.

**Avance quando conseguir:** justificar cada transformação e apresentar uma conclusão que outra pessoa consiga conferir no notebook ou no gráfico.

### Etapa 5 — Programação de banco de dados e fundamentos de BI

**Use:** sistema de reconciliação de notas dentro de `Faculdade/periodo 3/1 semestre/unidade 2/1 Fundamentos de programação com acesso a bancos de dados relacionais/`; depois, os materiais de BI, data warehouse, proteção de dados e evolução de bancos em `Faculdade/periodo 3/1 semestre/unidade 4/`.

**Aprenda:** separar as responsabilidades do código, validar dados, evitar duplicidade, salvar e consultar registros, entender transações e explicar o fluxo entre uma planilha, um programa e um banco de dados. Estude as regras de proteção de dados para entender por que nem todo dado deve ser coletado ou exibido.

**Projeto 3 — Reconciliação de notas:** primeiro desenhe em papel de onde vêm os dados e qual resultado o sistema precisa produzir. Depois execute o projeto existente, acompanhe uma função por vez e faça uma pequena mudança, como validar uma coluna ou detectar uma duplicidade. Não comece reescrevendo o projeto inteiro.

**Avance quando conseguir:** descrever o caminho dos dados, explicar como o programa detecta um problema e identificar onde uma operação pode falhar ou gerar duplicidade.

### Etapa 6 — Estruturas de dados e algoritmos

**Use:** materiais de `Faculdade/periodo 3/2 semestre/`, seguindo as quatro unidades na sequência da disciplina: tipos abstratos e listas; listas encadeadas, pilhas e filas; árvores; grafos, ordenação e busca.

**Aprenda na ordem:**

1. tipos abstratos de dados e listas sequenciais;
2. listas encadeadas, listas dinâmicas, pilhas e filas;
3. árvores e árvores binárias de busca;
4. balanceamento, grafos, ordenação e pesquisa binária.

**Prática:** para cada estrutura, desenhe primeiro alguns elementos no papel. Depois implemente uma operação pequena em Python (por exemplo, inserir, remover ou buscar) e teste com poucos valores. Compare a busca simples com a pesquisa binária em uma lista ordenada.

**Avance quando conseguir:** explicar como a estrutura guarda os elementos, simular uma operação à mão e descrever quando uma busca ou ordenação é útil. Não é preciso memorizar todos os algoritmos de uma vez.

### Etapa 7 — Machine Learning clássico

**Comece esta etapa depois de concluir o curso de vídeo e praticar Python, tabelas, estatística descritiva e preparação de dados.** Se algum tema parecer familiar, faça os exercícios para verificar; não precisa estudar em duplicidade.

**Use:** PDFs em `Faculdade/periodo 4/unidade 1/` até `Faculdade/periodo 4/unidade 4/` e o roteiro [Plano_de_estudos_Machine_Learning.md](Plano_de_estudos_Machine_Learning.md). O roteiro detalhado organiza os 12 PDFs em dez semanas e inclui práticas com Titanic e Wine.

**Aprenda na sequência:**

1. o que é aprendizado supervisionado e não supervisionado, classificação, regressão e pré-processamento;
2. Bayes e perceptron multicamadas;
3. kNN, treinamento, separação dos dados e avaliação;
4. qualidade dos dados, agrupamento e justificativa da escolha de um modelo.

**Projeto 4 — Comparar modelos:** use o laboratório `machine_learning_pratico/`. Comece por uma solução simples, depois compare os modelos indicados no roteiro. Separe treino e teste corretamente, examine erros e explique por que escolheu uma métrica. Nunca use o conjunto de teste repetidamente para escolher o modelo.

**Avance quando conseguir:** explicar o que o modelo tenta prever, como foi treinado, como foi avaliado e em quais casos pode errar.

### Etapa 8 — Matemática para compreender os modelos

Estude matemática aos poucos, junto dos assuntos que a usam. Não deixe esta etapa virar uma barreira para começar os projetos.

1. **Antes e durante estatística:** frações, porcentagens, razão, potências e leitura de gráficos.
2. **Durante análise e Bayes:** probabilidade, frequência, probabilidade condicional e interpretação de médias e dispersões.
3. **Durante modelos lineares e redes:** equações, funções, coordenadas, vetores, matrizes e produto escalar.
4. **Antes de Deep Learning mais avançado:** intuição de derivada, gradiente e otimização.

**Como praticar:** resolva um exemplo pequeno no papel, confira com Python e explique o que o número significa no problema. Se a fórmula parecer abstrata, desenhe ou use poucos valores antes de trabalhar com uma base grande.

### Etapa 9 — Deep Learning e uma especialização

Comece quando estiver confortável com Python, avaliação de Machine Learning e a ideia de treinar um modelo. Use as leituras complementares deste repositório de forma gradual, começando pelo material introdutório de Deep Learning e deixando os textos avançados para depois. Como material de apoio, consulte o [tutorial básico oficial do PyTorch](https://docs.pytorch.org/tutorials/beginner/basics/intro.html). O [curso de LLMs da Hugging Face](https://huggingface.co/learn/llm-course/chapter1/1) fica para depois de ganhar segurança com Python e Deep Learning.

**Aprenda:** tensores, camadas, função de perda, gradientes, otimizadores, divisão entre treino e validação e como conferir se o modelo está aprendendo ou decorando os exemplos.

**Projeto:** treine uma rede pequena para classificar imagens ou textos. Compare com uma solução mais simples, confira alguns exemplos que o modelo errou e escreva o que ainda não consegue resolver. Depois escolha uma área para continuar: linguagem, visão computacional, séries temporais ou recomendação. Não tente aprender todas ao mesmo tempo.

**Avance quando conseguir:** treinar uma rede pequena, medir seu desempenho em dados separados e mostrar exemplos em que acerta e falha.

## Em todos os projetos: cuidado e portfólio

Antes de apresentar um projeto, registre de onde vieram os dados, se podem ser usados para esse fim, quais grupos podem ser afetados e quais são os limites das conclusões. Não exponha informações pessoais.

Guarde três projetos bem explicados: uma análise de dados, uma comparação de modelos de Machine Learning e um projeto de IA aplicada. Para cada um, escreva a pergunta, a origem dos dados, como executar, o que descobriu, os erros e as limitações.

## Como saber se uma etapa terminou

Antes de passar adiante, tente responder sem consultar o material:

- O que este método ou ferramenta faz?
- Que problema resolve e que problema não resolve?
- Consigo reproduzir o exercício em um arquivo meu?
- O que acontece se eu mudar um dado ou uma decisão?
- Consigo explicar o resultado e uma limitação para outra pessoa?

Se ainda não, marque a dúvida no seu registro, volte ao exemplo menor e tente novamente. Revisar é parte normal do estudo.

## Organização prática dos seus arquivos

- `aulas/`: cópias das práticas e anotações das videoaulas.
- `Faculdade/`: materiais e projetos das disciplinas, organizados por período e unidade.
- `machine_learning_pratico/`: laboratórios guiados de Machine Learning.
- `machine_learning_pratico/DIARIO_DE_ESTUDO.md`: registre a data, o assunto, o exercício, a dúvida e o próximo passo.

Ao terminar um projeto, guarde um README curto com a pergunta, os dados usados, como executar, o que descobriu e as limitações. Um projeto que você consegue explicar vale mais para seu aprendizado do que vários arquivos copiados sem contexto.
