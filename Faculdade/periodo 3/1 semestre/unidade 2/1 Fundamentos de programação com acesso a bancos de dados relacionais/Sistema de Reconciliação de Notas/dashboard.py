import pandas as pd
import matplotlib.pyplot as plt

def gerar_relatorio_inovarh():
    print("📊 Gerando Relatório de Qualidade de Dados...")
    
    # 1. Carregar os dados que estão no CSV (O "Mundo Real")
    try:
        df_bruto = pd.read_csv('data/notas_fiscais_brutas.csv')
    except:
        print("Erro: O arquivo CSV não foi encontrado.")
        return

    total_bruto = len(df_bruto)

    # 2. Replicar a lógica de limpeza que o cliente (InovaRH) exigiu
    df_limpo = df_bruto.drop_duplicates(subset=['id_nota', 'hash_verificacao'])
    df_limpo = df_limpo.dropna(subset=['id_nota', 'valor_total'])
    df_limpo = df_limpo[df_limpo['valor_total'] > 0]
    
    total_aceito = len(df_limpo)
    total_rejeitado = total_bruto - total_aceito

    # 3. Criar a visualização profissional
    labels = [f'Válidas ({total_aceito})', f'Rejeitadas ({total_rejeitado})']
    valores = [total_aceito, total_rejeitado]
    cores = ["#4b27ae", "#e79d3c"] # Verde para sucesso, Vermelho para erro

    plt.style.use('ggplot')
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Gráfico de Barras para ser mais "Corporativo"
    barras = ax.bar(labels, valores, color=cores)
    
    ax.set_title('Resultado do Processo de Reconciliação - Projeto InovaRH', fontsize=14, fontweight='bold')
    ax.set_ylabel('Quantidade de Notas')
    
    # Adicionar os números em cima das barras
    for barra in barras:
        height = barra.get_height()
        ax.annotate(f'{height}',
                    xy=(barra.get_x() + barra.get_width() / 2, height),
                    xytext=(0, 3), 
                    textcoords="offset points",
                    ha='center', va='bottom')

    print(f"✅ Processamento: {total_bruto} lidas | {total_aceito} aceitas | {total_rejeitado} descartadas.")
    plt.show()

if __name__ == "__main__":
    gerar_relatorio_inovarh()