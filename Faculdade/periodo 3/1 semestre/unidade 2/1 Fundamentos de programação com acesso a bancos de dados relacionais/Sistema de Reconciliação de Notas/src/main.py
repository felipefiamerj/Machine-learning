from processor import ReconciliadorNotas
from database import DatabaseManager

def executar_migracao():
    # 1. Instanciar os módulos
    reconciliador = ReconciliadorNotas('data/notas_fiscais_brutas.csv')
    db = DatabaseManager() # Por padrão, criará um SQLite local para teste

    # 2. Executar a lógica de negócio (Reconciliação)
    dados_limpos = reconciliador.processar_dados()

    # 3. Persistir os dados (Agnóstico ao banco)
    db.salvar_dados(dados_limpos)

if __name__ == "__main__":
    executar_migracao()