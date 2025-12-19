import streamlit as st
import pandas as pd
import altair as alt

df = pd.DataFrame({
    "step": [1, 2, 3, 4],
    "latency": [120, 180, 160, 210]
})

chart = alt.Chart(df).mark_line(point=True).encode(
    x="step",
    y="latency"
)

st.altair_chart(chart, use_container_width=True)
