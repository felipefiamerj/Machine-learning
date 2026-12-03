from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

def aplicar_pca(df):
    features = ["populacao", "homicidios", "taxa_100k"]

    # 1. Seleciona apenas as linhas SEM NaN
    df_pca = df.dropna(subset=features)

    # 2. Matriz de atributos
    X = df_pca[features]

    # 3. Normalização
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # 4. PCA
    pca = PCA(n_components=1)
    componentes = pca.fit_transform(X_scaled)

    # 5. Cria coluna vazia no df original
    df["indice_violencia"] = None

    # 6. Preenche só onde o PCA foi aplicado
    df.loc[df_pca.index, "indice_violencia"] = componentes.flatten()

    return df
