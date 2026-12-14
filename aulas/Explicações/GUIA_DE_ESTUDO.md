# Guia para estudar e praticar na pasta aulas

Esta pasta é seu caderno de acompanhamento do curso em vídeo. Salve aqui uma cópia de trabalho para cada aula, com o código que você acompanhou, suas anotações e pelo menos uma alteração sua.

Já existe o arquivo aula1.ipynb, com exemplos de Iris, gráficos e um classificador SVM. Preserve esse arquivo. Para as próximas aulas, use nomes claros, por exemplo aula02_primeiros_passos.ipynb, aula03_classificacao.ipynb e assim por diante. Se aula1.ipynb não for a aula 1 do curso, não renomeie: inclua o número e o tema do vídeo nos novos nomes.

## Um jeito simples de estudar cada vídeo

1. Assista a um trecho curto. Em vídeos longos, faça pausas a cada 25–40 minutos.
2. Antes de copiar o código, escreva uma frase dizendo o que espera que ele faça.
3. Copie o código para células separadas e execute uma célula por vez.
4. Mude uma coisa pequena: um valor, uma coluna, o número de vizinhos ou o tipo de gráfico.
5. Compare o resultado com o original. Escreva o que mudou e por quê.
6. Anote a mensagem de erro inteira e o que resolveu. Erros fazem parte do treino.
7. Termine com três linhas: “aprendi”, “ainda não entendi” e “quero perguntar”.

Em um Jupyter Notebook, as células Markdown são para títulos e explicações; as células Code são para Python. Você também pode abrir o .ipynb no Google Colab, pelo navegador, e baixar uma cópia ao terminar.

## Sequência do curso de vídeo

Siga a sequência do curso [Introdução ao Aprendizado de Máquina — Programação Dinâmica](https://pgdinamica.com/cursos/introducao-ao-aprendizado-de-maquina/). Marque cada aula concluída no próprio curso e registre a prática neste diretório.

| Aula | Tema | Depois do vídeo |
|---|---|---|
| 1 | O que é Machine Learning? | Explique com um exemplo como um modelo aprende a partir de dados. |
| 2 | Algoritmos dependem da supervisão humana? | Diferencie dados com rótulo e dados sem rótulo. |
| 3 | Intuição sobre classificação | Crie dois exemplos de classificação e um de regressão. |
| 4 | Primeiros passos com Scikit-learn | Identifique quais linhas carregam os dados, treinam e fazem previsão. |
| 5 | Classificação com SVM | Anote o que são entradas X e resposta y; teste uma mudança pequena nos dados ou parâmetro. |
| 6 | Matriz de confusão | Diga o que significa cada quadrante e dê um exemplo de erro. |
| 7 | Classificação com k-vizinhos (k-NN) | Compare o que acontece quando muda o número de vizinhos k. |
| 8 | Do zero ao primeiro modelo | Divida o vídeo em partes; no fim, refaça o fluxo sem copiar as células de resultado. |
| 9 | Codificando variáveis categóricas | Registre como uma categoria, como “porto”, vira números para o modelo. |
| 10 | Análise exploratória | Escolha uma variável, faça um gráfico e escreva uma observação sem afirmar causa. |
| 11 | Pipelines e validação cruzada | Desenhe ou descreva a ordem: preparar dados, treinar e avaliar em várias divisões. |
| 12 | Ajuste de hiperparâmetros | Compare duas configurações e anote qual critério foi usado para escolher. |
| 13 | Introdução ao AutoML com PyCaret | Resuma o que a ferramenta automatizou e o que ainda precisa ser decidido por você. |
| 14 | Por que um modelo não funciona? | Liste duas causas possíveis e uma forma de investigar cada uma. |

As aulas 8, 10, 11, 12 e 13 são longas. Trate cada bloco de 25–40 minutos como uma sessão; não precisa terminar uma aula extensa de uma vez. O vídeo ensina o exemplo; a alteração feita por você é o exercício.

## Revisão rápida de Python para iniciantes

Se o código ficar difícil, faça esta revisão antes de retomar. Rode os exemplos em células separadas e tente prever o resultado.

### 1. Variáveis e tipos

Uma variável guarda um valor com um nome. Texto fica entre aspas; números podem ser inteiros ou decimais.

~~~python
nome = "Ana"
idade = 20
nota = 8.5

print(nome)
print(idade + 1)
print(nota >= 7)
~~~

**Tente:** troque os valores e veja o que muda. True e False são respostas verdadeiro/falso.

### 2. Listas e repetição

Uma lista guarda vários valores. for repete uma ação para cada item.

~~~python
notas = [7, 8, 10]
for nota in notas:
    print(nota)
~~~

**Tente:** acrescente uma nota à lista. Depois calcule a média com sum(notas) / len(notas).

### 3. Condições e funções

if escolhe entre caminhos. Uma função agrupa instruções que podem ser reutilizadas.

~~~python
def aprovado(nota):
    if nota >= 7:
        return "aprovado"
    return "revisar"

print(aprovado(8))
print(aprovado(5))
~~~

**Tente:** mude a nota mínima para 6 e teste os dois resultados.

### 4. Tabelas e Machine Learning

Uma tabela tem linhas e colunas. Em Machine Learning, X costuma guardar as informações de entrada e y a resposta que queremos prever. No notebook que já está na pasta, observe como o Iris é transformado em uma tabela e como o SVM é treinado.

~~~python
import pandas as pd

dados = pd.DataFrame({
    "horas_de_estudo": [1, 2, 4],
    "passou": [0, 0, 1],
})
print(dados.head())
print(dados.shape)   # quantidade de linhas e colunas
print(dados.columns) # nomes das colunas
~~~

**Tente:** acrescente uma linha e confira como mudaram head() e shape. Ainda não precisa decorar Pandas; o objetivo é reconhecer a tabela e suas colunas.

### Se aparecer um erro

Leia a última linha da mensagem: normalmente ela informa o tipo do problema. Confira se o nome da variável foi escrito igual, se faltam parênteses ou aspas e se executou as células anteriores. Copie a mensagem para o caderno; não apague o código todo por causa de um erro.

## Depois dos 14 vídeos

Volte ao [roteiro principal](../../PLANO_INTEGRADO_FACULDADE_CIENCIA_DE_DADOS_IA.md) e comece pela Etapa 1. Siga as etapas na ordem. Quando o roteiro chegar à Etapa 7, abra o [plano detalhado de Machine Learning](../../Plano_de_estudos_Machine_Learning.md) e os laboratórios em `machine_learning_pratico/`; eles ensinam os modelos com mais prática, incluindo Titanic e Wine.
