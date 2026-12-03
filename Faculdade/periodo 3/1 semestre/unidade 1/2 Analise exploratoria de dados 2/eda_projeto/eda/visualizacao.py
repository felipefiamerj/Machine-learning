import matplotlib.pyplot as plt
import seaborn as sns

def plot_histogramas(df):
    df.hist(figsize=(15, 10))
    plt.tight_layout()
    plt.show()

def plot_correlacao(df):
    df_numerico = df.select_dtypes(include="number")

    plt.figure(figsize=(8, 6))
    sns.heatmap(df_numerico.corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Matriz de Correlação")
    plt.tight_layout()
    plt.show()

def plot_boxplots(df):
    for col in df.select_dtypes(include="number"):
        plt.figure()
        sns.boxplot(x=df[col])
        plt.title(f"Boxplot - {col}")
        plt.show()
