import pandas as pd
from sqlalchemy import create_engine, text

# --- CONFIGURAÇÃO ---
ARQUIVO_CSV = 'data/notas_fiscais_brutas.csv'
DB_CONNECTION = 'sqlite:///inovarh_moderno.db' # Banco de dados local

def testar_fluxo():
    print("🚀 Iniciando Teste de Modernização InovaRH...")

    # 1. LEITURA (Simulando a entrada de dados do legado)
    try:
        df = pd.read_csv(ARQUIVO_CSV)
    except FileNotFoundError:
        print("❌ Erro: Arquivo CSV não encontrado na pasta data/.")
        return

    # 2. RECONCILIAÇÃO (O que o cliente pediu no Desafio.docx)
    print("🧹 Limpando e reconciliando dados...")
    
    # Remove duplicatas baseadas no ID e Hash
    df_limpo = df.drop_duplicates(subset=['id_nota', 'hash_verificacao'], keep='first')
    
    # Converte datas e remove valores negativos ou vazios
    df_limpo['data_emissao'] = pd.to_datetime(df_limpo['data_emissao'], errors='coerce')
    df_limpo = df_limpo.dropna(subset=['id_nota', 'valor_total'])
    df_limpo = df_limpo[df_limpo['valor_total'] > 0]

    # 3. CARGA (Usando Abstração de Banco de Dados - Conceito JDBC/ORM)
    print("🔗 Conectando ao banco de dados agnóstico...")
    engine = create_engine(DB_CONNECTION)
    
    # Salva no banco (equivalente ao que José fez no 'Na Prática.docx')
    df_limpo.to_sql('notas_fiscais', engine, if_exists='replace', index=False)
    
    print("✅ Dados carregados com sucesso!")

    # 4. VALIDAÇÃO (Provando que funcionou)
    print("\n--- CONSULTA DE VALIDAÇÃO (SELECT SQL) ---")
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM notas_fiscais")).fetchall()
        for row in result:
            print(f"Nota ID: {row[0]} | Valor: R$ {row[3]} | Status: {row[4]}")

if __name__ == "__main__":
    testar_fluxo()