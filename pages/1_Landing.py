import streamlit as st

st.set_page_config(page_title="DisasterFin | Home", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}
h1, h2, h3 { color: #00f5d4; }
div.stButton > button {
    background-color: #00f5d4;
    color: black;
    border-radius: 10px;
    font-weight: bold;
    padding: 10px 24px;
}
.stApp {
    background-image: radial-gradient(circle at 20% 20%, rgba(0,255,255,0.1), transparent),
                      radial-gradient(circle at 80% 80%, rgba(255,0,255,0.1), transparent);
}
.card {
    background: rgba(0,245,212,0.06);
    border: 1px solid rgba(0,245,212,0.2);
    border-radius: 14px;
    padding: 24px;
    margin-bottom: 16px;
}
</style>
""", unsafe_allow_html=True)

# ── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; padding: 60px 0 30px 0;'>
    <p style='color:#00f5d4; letter-spacing:6px; font-size:13px;'>CAPSTONE PROJECT · DATA SCIENCE</p>
    <h1 style='font-size:3.2em; font-weight:900; color:white; margin:10px 0;'>
        Disaster<span style='color:#00f5d4;'>Fin</span>
    </h1>
    <p style='color:#4a5980; font-size:1.15em; max-width:560px; margin:0 auto;'>
        Analyzing the impact of global natural disasters on Indian stock market performance
        using machine learning and statistical analysis.
    </p>
</div>
""", unsafe_allow_html=True)

# ── METRICS ───────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Companies Tracked", "16")
c2.metric("Disasters Analysed", "23+")
c3.metric("Years Covered", "2001–2023")
c4.metric("Sectors", "7")
c5.metric("ML Models", "2")

st.markdown("---")

# ── PROBLEM STATEMENT ─────────────────────────────────────────────────────────
st.header(" Problem Statement")
st.markdown("""
Natural disasters cause widespread economic disruption. But how exactly do they affect
individual companies and sectors in the Indian stock market? And can we **predict** the
magnitude of impact before it happens?

This project answers those questions using **real stock price data**, **historical disaster records**,
**exploratory data analysis**, and **machine learning models**.
""")

st.markdown("---")

# ── NAVIGATION GUIDE ──────────────────────────────────────────────────────────
st.header("🗺️ Navigate the App")

col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class='card'>
        <h3> About</h3>
        <p style='color:#4a5980;'>Learn about the methodology — how we collect data,
        calculate price changes, and classify impact levels.</p>
    </div>
    <div class='card'>
        <h3>Dashboard</h3>
        <p style='color:#4a5980;'>High-level overview charts — impact by disaster type,
        company-wise distribution, and overall trends.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card'>
        <h3> EDA</h3>
        <p style='color:#4a5980;'>Deep exploratory analysis — correlations, outliers,
        sector resilience scores, and hypothesis testing.</p>
    </div>
    <div class='card'>
        <h3> ML Model</h3>
        <p style='color:#4a5980;'>Random Forest classifier + regressor with performance metrics.
        Includes a live prediction tool — enter a scenario and get a prediction.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ── DATA SOURCES ──────────────────────────────────────────────────────────────
st.header("📂 Data Sources")
col1, col2, col3 = st.columns(3)
col1.info("**Disaster Data**\nScraped from Wikipedia — List of Natural Disasters by Death Toll")
col2.info("**Stock Data**\nDownloaded via yfinance API — NSE listed Indian companies")
col3.info("**Final Dataset**\nMerged & optimized dataset with before/after price windows")

st.markdown("---")

# ── TEAM ──────────────────────────────────────────────────────────────────────
st.header("👥 Team")
st.markdown("*Add your team member names here.*")
