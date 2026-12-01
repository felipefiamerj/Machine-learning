# Diário de estudo — Machine Learning

Marque uma etapa depois de assistir, praticar e explicar com suas palavras. Registre erros e dúvidas; eles viram material da aula seguinte.

## Curso em vídeo — Introdução ao Aprendizado de Máquina

- [ ] Aula 1 — O que é Machine Learning?
- [ ] Aula 2 — Supervisão humana e rótulos
- [ ] Aula 3 — Classificação
- [ ] Aula 4 — Primeiros passos com Scikit-learn
- [ ] Aula 5 — SVM
- [ ] Aula 6 — Matriz de confusão
- [ ] Aula 7 — k-NN
- [ ] Aula 8 — Do zero ao primeiro modelo
- [ ] Aula 9 — Variáveis categóricas
- [ ] Aula 10 — Análise exploratória
- [ ] Aula 11 — Pipelines e validação cruzada
- [ ] Aula 12 — Ajuste de hiperparâmetros
- [ ] Aula 13 — AutoML com PyCaret
- [ ] Aula 14 — Por que um modelo não funciona?

**Meu próximo vídeo:**  
**Arquivo salvo em aulas/:**  
**O que consegui executar:**  
**Minha dúvida principal:**

---
## Unidade 1 — Fundamentos e preparo de dados

- [ ] Diferencio supervisionado, não supervisionado, semissupervisionado e reforço.
- [ ] Diferencio classificação, regressão e agrupamento.
- [ ] Identifico previsores, rótulo, treino e teste.
- [ ] Sei apontar limpeza, integração, redução, transformação e discretização.
- [ ] Executei o diagnóstico e escrevi decisões sobre os dados.

**Minhas dúvidas:**

**Minha explicação com minhas palavras:**

## Unidade 2 — Bayes e MLP

- [ ] Sei descrever a regra de Bayes e o papel da probabilidade condicional.
- [ ] Sei o que significa a hipótese ingênua de independência.
- [ ] Sei identificar entradas, pesos, viés, camadas e treinamento de uma MLP.
- [ ] Comparei parâmetros de Naive Bayes, kNN e/ou MLP sem olhar só para acurácia.

**Minhas dúvidas:**

**Minha explicação com minhas palavras:**

## Unidade 3 — kNN e avaliação

- [ ] Expliquei por que escala importa para distâncias.
- [ ] Comparei kNN com e sem padronização no conjunto Wine.
- [ ] Diferencio treino, validação cruzada e teste reservado.
- [ ] Sei ler matriz de confusão, precisão, recall, F1 e AUC.
- [ ] Usei uma Pipeline para evitar vazamento de dados.

**Minhas dúvidas:**

**Minha explicação com minhas palavras:**

## Unidade 4 — Qualidade, agrupamento e justificativa

- [ ] Tratei ausentes e valores extremos com justificativa.
- [ ] Treinei k-means sem usar o alvo.
- [ ] Comparei valores de k por inércia e silhueta.
- [ ] Ajustei o limiar usando validação, sem escolher no teste.
- [ ] Justifiquei a métrica e o modelo escolhido.
- [ ] Salvei, carreguei e usei a Pipeline em uma previsão nova.

**Minhas dúvidas:**

**Minha explicação com minhas palavras:**

## Sessões

| Data | Unidade/tema | O que pratiquei | O que aprendi | Próxima dúvida |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |


## Resultados dos laboratórios executados

Estes resultados foram obtidos ao preparar os exemplos do curso. Eles servem como referência para você reproduzir e explicar; não marcam as caixas de estudo pessoal acima.

- Diagnóstico Titanic: 891 linhas; 177 idades ausentes; 688 cabines ausentes; 2 embarques ausentes; 107 linhas idênticas sem identificador individual; alvo com 61,6% de classe 0 e 38,4% de classe 1.
- Pré-processamento: divisão estratificada de 712 treino e 179 teste; depois da imputação, escala e codificação, os dados ficaram com 10 colunas e sem ausentes.
- Bayes com sexo: P(sobreviveu) = 0,384; P(mulher | sobreviveu) = 0,681; P(mulher) = 0,352; P(sobreviveu | mulher) = 0,742.
- Titanic, busca integrada: kNN escolhido pela validação cruzada; teste com acurácia 0,799, AUC 0,843 e recall de sobreviventes 0,667.
- MLP inicial: teste com acurácia 0,687, AUC 0,752 e recall de sobreviventes 0,377.
- MLP ajustada para recall: validação com recall médio 0,898; teste com recall de sobreviventes 0,623 e AUC 0,841.
- Wine, kNN com k=5: acurácia 0,778 sem escala e 0,933 com StandardScaler na divisão usada.
- Wine, validação cruzada do kNN padronizado: acurácia média 0,955 (desvio 0,043); teste reservado com acurácia 0,933.
- Titanic, k-means: melhor silhueta entre k=2 a 8 ocorreu em k=5, com 0,431. O rótulo survived foi usado apenas depois, para descrever grupos.
- Inferência didática: passageiro fictício recebeu classe 0 e probabilidade estimada de sobrevivência de 44,4% no modelo salvo.

### Próxima prática do aluno

Reproduzir ao menos um laboratório, anotar o resultado obtido no computador e explicar com as próprias palavras o que mudou quando padronizamos o Wine e por que mantivemos treino e teste separados.

- ROC e limiar: limiar escolhido na validação = 0,37; no teste, limiar 0,50 teve precisão 0,684, recall 0,783 e F1 0,730; limiar 0,37 teve precisão 0,620, recall 0,826 e F1 0,708; AUC do teste = 0,837. O recall aumentou e a precisão caiu neste teste.
