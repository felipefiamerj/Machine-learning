import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns

df = pd.read_csv('dados_geramais.csv')

media_idade_internados = df[df['internado_ultimo_ano'] == 1]['idade'].mean()
print(f'Média de idade dos internados: {media_idade_internados:.2f} anos')
print(df.groupby('diabetes')['colesteerol'].mean())


uso_alto = df[df['uso_app_dias_mes'] > 20]['gasto_anual_plano'].mean()
uso_baixo = df[df['uso_app_dias_mes'] <= 20]['gasto_anual_plano'].mean()
print(f'Gasto Médio Engajados: {uso_alto:.2f} \n Gasto médio não engajandos: {uso_baixo:.2f}')


anomalias = df[(df['imc'] > 35) & (df['historico_familiar_risco'] == 0)]
print(f'Total de possiveis casos de risco não mapeados: \n {len(anomalias)}')

gasto_regiao = df.groupby('regiao')['gasto_anual_plano'].sum().sort_values(ascending=False)
print(gasto_regiao)

correlacao = df[['pressao_arterial', 'gasto_anual_plano']].corr() # pyright: ignore[reportCallIssue]
print(correlacao)