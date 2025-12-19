import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.DataFrame({
    "tokens": [100, 200, 300, 400],
    "latency": [0.8, 1.2, 1.6, 2.1]
})

fig = px.scatter(df, x="tokens", y="latency", title="Tokens vs Latency")
st.plotly_chart(fig, use_container_width=True)
