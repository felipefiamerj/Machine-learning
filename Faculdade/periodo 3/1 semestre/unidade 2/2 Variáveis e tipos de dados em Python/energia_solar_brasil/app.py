import streamlit as st
import pandas as pd
from src.generator import gerar_dados
from src.preprocessing import carregar_e_limpar_dados
from src.analysis import calcular_gastos
from src.analysis import calcular_gastos, simular_energia_solar

st.set_page_config(page_title="Energia Solar Brasil", layout="wide")

st.title("🇧🇷 Simulador Nacional de Consumo de Energia Elétrica")

if st.button("🔁 Gerar novo dataset"):
    gerar_dados()
    st.success("Dataset gerado!")

df = carregar_e_limpar_dados()
df = calcular_gastos(df)

st.subheader("📊 Amostra dos dados")
st.dataframe(df.head(20))

st.subheader("⚡ Distribuição do consumo mensal (kWh)")
st.bar_chart(df["consumo_kwh_mensal"])

st.subheader("💰 Custo médio mensal (R$)")
st.metric("Média mensal", f"R$ {df['custo_mensal'].mean():.2f}")


economia = st.slider("🔋 Percentual médio de economia com energia solar (%)", 30, 90, 60)
df = simular_energia_solar(df, economia / 100)

st.subheader("🌞 Economia média mensal com energia solar")
st.metric("Economia média (R$)", f"R$ {df['economia_mensal'].mean():.2f}")
