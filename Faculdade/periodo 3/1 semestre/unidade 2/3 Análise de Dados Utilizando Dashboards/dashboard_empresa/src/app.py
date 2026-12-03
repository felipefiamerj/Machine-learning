import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Corporativo", layout="wide")

st.markdown("""
**Dashboard Corporativo de Indicadores**  
Projeto acadêmico aplicado à visualização de dados empresariais com Python + Streamlit.

Use os filtros à esquerda para explorar os dados.
""")

st.title("📊 Dashboard Corporativo ")

# ===== Carregar dados =====
df_prod = pd.read_csv("../data/producao.csv", parse_dates=["data"])
df_vendas = pd.read_csv("../data/vendas.csv", parse_dates=["data"])
df_rh = pd.read_csv("../data/rh.csv")

# ===== Filtro de data =====
st.sidebar.header("🔎 Controles do Dashboard")
st.sidebar.caption("Use os filtros abaixo para refinar a análise")

data_inicio = st.sidebar.date_input("📅 Data inicial", df_prod["data"].min())
data_fim = st.sidebar.date_input("📅 Data final", df_prod["data"].max())

mask_prod = (df_prod["data"] >= pd.to_datetime(data_inicio)) & (df_prod["data"] <= pd.to_datetime(data_fim))
mask_vendas = (df_vendas["data"] >= pd.to_datetime(data_inicio)) & (df_vendas["data"] <= pd.to_datetime(data_fim))

df_prod_f = df_prod[mask_prod]
df_vendas_f = df_vendas[mask_vendas]

if df_prod_f.empty or df_vendas_f.empty:
    st.warning("⚠️ Nenhum dado encontrado para o período selecionado.")
    st.stop()

st.subheader("📌 Indicadores principais")

col1, col2, col3, col4 = st.columns(4)

col1.metric("📦 Produção Total", int(df_prod_f["producao"].sum()))
col2.metric("❌ Total de Defeitos", int(df_prod_f["defeitos"].sum()))
col3.metric("💰 Faturamento", f"R$ {df_vendas_f['faturamento'].sum():,.2f}")
col4.metric("📈 Média diária de vendas", f"R$ {df_vendas_f['faturamento'].mean():,.2f}")

produto_selecionado = st.sidebar.selectbox(
    "📦 Filtrar por produto",
    ["Todos"] + list(df_vendas["produto"].unique())
)
if produto_selecionado != "Todos":
    df_vendas_f = df_vendas_f[df_vendas_f["produto"] == produto_selecionado]

# ===== Gráficos =====
st.divider()
aba_prod, aba_vendas, aba_rh = st.tabs(["🏭 Operações", "💰 Comercial", "👨‍💼 Pessoas"])
with aba_prod:
    st.subheader("📦 Produção")
    fig_prod = px.line(df_prod_f, x="data", y="producao", title="Produção ao longo do tempo")
    st.plotly_chart(fig_prod, use_container_width=True)

with aba_vendas:
    st.subheader("📊 Vendas")
    fig_vendas = px.bar(df_vendas_f, x="data", y="faturamento", title="Faturamento por dia")
    st.plotly_chart(fig_vendas, use_container_width=True)
with aba_rh:
    st.subheader("👥 RH - Faltas por setor")
    fig_rh = px.bar(df_rh, x="setor", y="faltas", title="Faltas por setor")
    st.plotly_chart(fig_rh, use_container_width=True)

# ===== Exportação =====
st.divider()
st.subheader("📥 Exportar dados filtrados")

st.download_button(
    label="Baixar produção filtrada (CSV)",
    data=df_prod_f.to_csv(index=False).encode("utf-8"),
    file_name="producao_filtrada.csv",
    mime="text/csv"
)

st.download_button(
    "📥 Baixar vendas filtradas (CSV)",
    df_vendas_f.to_csv(index=False).encode("utf-8"),
    file_name="vendas_filtradas.csv",
    mime="text/csv"
)