from sqlalchemy import create_engine, text

class NotaFiscalDAO:
    def __init__(self, db_url):
        # Aqui simulamos o Driver Tipo 4 (Pure Java) mencionado no infografico.docx
        # No Python, o SQLAlchemy faz esse papel de conexão direta
        self.engine = create_engine(db_url)

    def inserir_lote(self, df):
        """Salva o DataFrame no banco de forma segura"""
        try:
            df.to_sql('notas_fiscais', self.engine, if_exists='replace', index=False)
            return True
        except Exception as e:
            print(f"Erro de persistência: {e}")
            return False

    def buscar_todas(self):
        with self.engine.connect() as conn:
            return conn.execute(text("SELECT * FROM notas_fiscais")).fetchall()