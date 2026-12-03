from sqlalchemy import create_engine

class DatabaseManager:
    def __init__(self, db_url="sqlite:///inovarh_database.db"):
        # O Engine é o nosso "Driver JDBC"
        self.engine = create_engine(db_url)

    def salvar_dados(self, df, tabela="notas_fiscais"):
        try:
            # Inserção segura (o pandas + sqlalchemy já previne SQL Injection aqui)
            df.to_sql(tabela, self.engine, if_exists='append', index=False)
            print(f"✅ Sucesso: Dados inseridos na tabela '{tabela}'.")
        except Exception as e:
            print(f"❌ Erro ao conectar/salvar no banco: {e}")