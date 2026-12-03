import pandas as pd

from src.limpeza import limpar_dados
from src.tratamento import imputar_valores
from src.features import criar_features
from src.pca import aplicar_pca

# 1. Carregar dados brutos
df = pd.read_csv("dados/homicidios_portfolio_raw.csv")

# 2. Limpeza
df = limpar_dados(df)

# 3. Tratamento estatístico
df = imputar_valores(df)

# 4. Feature engineering
df = criar_features(df)

# 5. PCA
df = aplicar_pca(df)

# 6. Salvar dados tratados
df.to_csv("dados/homicidios_portfolio_clean.csv", index=False)

print("✅ Pipeline executado com sucesso!")
