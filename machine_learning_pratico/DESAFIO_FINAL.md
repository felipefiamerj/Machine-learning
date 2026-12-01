# Desafio final — desenvolver, justificar e apresentar um modelo

Este desafio reúne as quatro unidades. Use o Titanic como projeto principal e o Wine para a tarefa específica de kNN. O objetivo não é buscar a maior pontuação a qualquer custo: é construir um processo correto e explicar cada decisão.

## Parte 1 — Definir o problema (Unidade 1)

1. Escreva em uma frase o que o sistema tenta prever.
2. Indique quais colunas são previsores X e qual coluna é o alvo y.
3. Explique por que survived é classificação e não regressão.
4. Identifique uma coluna que não pode entrar como previsora por revelar o alvo.

## Parte 2 — Auditar e preparar os dados (Unidades 1 e 4)

1. Rode o diagnóstico e faça uma tabela com ausências, duplicatas e possíveis extremos.
2. Para cada problema, escolha: manter, imputar, transformar ou remover. Justifique.
3. Explique por que não apagamos automaticamente as linhas idênticas nem as tarifas altas.
4. Confira se a imputação, escala e codificação são ajustadas somente no treino.

## Parte 3 — Comparar algoritmos (Unidades 2 e 3)

1. Rode o cálculo manual de Bayes e explique a diferença entre P(sobreviveu | mulher) e P(mulher | sobreviveu).
2. Treine a MLP básica e a MLP ajustada. Compare recall, precisão e AUC.
3. Rode o kNN de Wine com e sem StandardScaler. Explique por que a distância muda.
4. Use a validação cruzada para comparar variação entre divisões.
5. No projeto integrado, diga qual modelo venceu segundo o critério configurado e qual métrica orientou a decisão.

## Parte 4 — Avaliar e escolher o limiar (Unidade 4)

1. Interprete uma matriz de confusão: quais erros são falsos positivos e quais são falsos negativos?
2. No laboratório ROC, compare limiar 0,50 com o valor escolhido na validação.
3. Diga qual métrica subiu, qual caiu e qual erro você preferiria reduzir neste exemplo. Justifique.
4. Explique por que o limiar não foi escolhido olhando o teste.

## Parte 5 — Agrupar sem rótulo e apresentar (Unidade 4)

1. Rode k-means e informe o k escolhido, a inércia e a silhueta.
2. Confirme que survived não entrou nas colunas usadas para formar os grupos.
3. Descreva os grupos com idade, classe e tarifa. Só depois observe a taxa de sobrevivência como informação descritiva.
4. Escreva um resumo final de até uma página com: problema, dados, preparo, modelos, métrica, decisão e limitações.

## Critérios de domínio (20 pontos)

- **4 pontos:** distingue tipo de aprendizagem, tarefa, previsores e alvo.
- **4 pontos:** identifica problemas dos dados e justifica tratamentos.
- **4 pontos:** explica Bayes, kNN e MLP sem confundir seus mecanismos.
- **4 pontos:** separa treino, validação e teste e interpreta métricas corretamente.
- **4 pontos:** descreve grupos, limiar e limitações sem afirmar causalidade.

Considere o desafio concluído quando conseguir defender suas escolhas sem depender de decorar a pontuação. Anote dúvidas e respostas no diário de estudo; posso corrigir seu relatório etapa por etapa.
