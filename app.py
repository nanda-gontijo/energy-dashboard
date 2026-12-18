
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("⚡ Energy Dashboard")

# Criando os dados
dados = {
    "Mês": ["Janeiro", "Fevereiro", "Março"],
    "Consumo": [1200, 1450, 1480]
}

# Transformando os dados em uma tabela
df = pd.DataFrame(dados)

# Calculando os indicadores
total = df["Consumo"].sum()
media = df["Consumo"].mean()

col1, col2 = st.columns(2)

col1.metric("Consumo total", f"{total} kWh")
col2.metric("Consumo médio", f"{media:.1f} kWh")

# Criando o gráfico
grafico = px.bar(
    df,
    x="Mês",
    y="Consumo",
    title="Consumo mensal de energia"
)

st.plotly_chart(grafico)

# Exibindo a tabela
st.dataframe(df)
