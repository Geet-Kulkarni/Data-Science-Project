#Dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px

st.markdown("""
<style>
.stApp {
    background-color: #0b1f3a;
    color: white;
}

h1, h2, h3 {
    color: #4cc9f0;
}

/* Buttons */
div.stButton > button {
    background-color: #4cc9f0;
    color: black;
    border-radius: 10px;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: white !important;
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #a8dadc !important;
}
</style>
""", unsafe_allow_html=True)

df = pd.read_csv("data/final_optimized_dataset.csv")

st.title("📊 Overall Disaster Impact Overview")

# FIXED GRAPH
fig1 = px.bar(
    df,
    x="Type",   # ✅ correct column
    y="Change (%)",   # ✅ correct column
    color="Impact",   # ✅ correct column
    title="Overall Impact by Disaster Type"
)

st.plotly_chart(fig1, use_container_width=True)

# SECOND GRAPH
fig2 = px.box(
    df,
    x="Company",
    y="Change (%)",
    title="Company-wise Impact Distribution"
)

st.plotly_chart(fig2, use_container_width=True)

st.markdown("""
<style>
.stApp {
    background-image: radial-gradient(circle at 20% 20%, rgba(0,255,255,0.2), transparent),
                      radial-gradient(circle at 80% 80%, rgba(255,0,255,0.2), transparent);
}
</style>
""", unsafe_allow_html=True)