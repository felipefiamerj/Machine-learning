import pandas as pd

class ReconciliadorNotas:
    def __init__(self, path_csv):
        self.path_csv = path_csv

    def processar_dados(self):
        print(f"--- Iniciando leitura de: {self.path_csv} ---")
        
        # Carrega o CSV
        df = pd.read_csv(self.path_csv)

        # 1. REMOÇÃO DE DUPLICADOS (Baseado no Desafio.docx)
        # Remove se o ID e o Hash forem iguais, mantendo a primeira ocorrência
        antes = len(df)
        df = df.drop_duplicates(subset=['id_nota', 'hash_verificacao'], keep='first')
        print(f"Registros duplicados removidos: {antes - len(df)}")

        # 2. PADRONIZAÇÃO DE DATAS
        # Transforma formatos variados (01/10/2023 ou 2023-10-01) em padrão ISO
        df['data_emissao'] = pd.to_datetime(df['data_emissao'], dayfirst=False, errors='coerce')

        # 3. LIMPEZA DE DADOS INVÁLIDOS
        # Remove linhas onde o ID ou Valor Total estão vazios ou negativos
        df = df.dropna(subset=['id_nota', 'valor_total'])
        df = df[df['valor_total'] > 0]
        
        print(f"Processamento concluído. {len(df)} registros válidos.")
        return df