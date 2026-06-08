import streamlit as st
import pandas as pd

# Load data
df = pd.read_csv("../data/players_data_2024_2025.csv")

st.title("⚽ Football Analytics Dashboard")

st.write("Dataset Overview")

st.write(df.head())

import plotly.express as px

top10 = df.nlargest(10, "Gls")

fig = px.bar(
    top10,
    x="Player",
    y="Gls",
    title="Top 10 Goal Scorers"
)

st.plotly_chart(fig, use_container_width=True)