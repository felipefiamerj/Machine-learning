import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- CONFIGURAÇÃO ----------------
st.set_page_config(
    page_title="Violência no Brasil",
    layout="wide"
)

# ---------------- DADOS ----------------
@st.cache_data
def load_data():
    return pd.read_csv("dados/homicidios_portfolio_clean.csv")

df = load_data()

# ---------------- SIDEBAR ----------------
st.sidebar.title("Filtros")

ufs = st.sidebar.multiselect(
    "Estados",
    options=sorted(df["uf"].unique()),
    default=["SP", "RJ", "MG"]
)

anos = st.sidebar.slider(
    "Ano",
    int(df["ano"].min()),
    int(df["ano"].max()),
    (2017, 2022)
)

df_filtro = df[
    (df["uf"].isin(ufs)) &
    (df["ano"].between(anos[0], anos[1]))
]

# ---------------- TÍTULO ----------------
st.title("📊 Violência no Brasil — Análise Exploratória")

# ---------------- MÉTRICAS ----------------
col1, col2, col3 = st.columns(3)

col1.metric(
    "Registros analisados",
    f"{len(df_filtro):,}".replace(",", ".")
)

col2.metric(
    "Taxa média por 100k",
    f"{df_filtro['taxa_100k'].mean():.2f}"
)

col3.metric(
    "Índice médio de violência (PCA)",
    f"{df_filtro['indice_violencia'].mean():.2f}"
)

st.divider()

# ---------------- GRÁFICOS ----------------
col1, col2 = st.columns(2)

with col1:
    fig_box = px.box(
        df_filtro,
        x="uf",
        y="taxa_100k",
        title="Distribuição da Taxa de Homicídios por Estado",
        points="outliers"
    )
    st.plotly_chart(fig_box, use_container_width=True)

with col2:
    df_bar = (
        df_filtro
        .groupby("uf", as_index=False)["indice_violencia"]
        .mean()
    )

    fig_bar = px.bar(
        df_bar,
        x="uf",
        y="indice_violencia",
        title="Índice Médio de Violência (PCA)"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

st.divider()

# ---------------- TABELA ----------------
st.subheader("📄 Amostra dos dados tratados")
st.dataframe(df_filtro.head(100))
