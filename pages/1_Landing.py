import streamlit as st

st.set_page_config(page_title="DisasterFin | Home", layout="wide")

# ===================== CUSTOM CSS =====================
st.markdown("""
<style>

/* ===== Background ===== */
.stApp {
    background: linear-gradient(135deg, #0a0f1c, #0f2027, #1a2a3a);
    color: #e6f1ff;
    font-family: 'Segoe UI', sans-serif;
}

/* ===== Subtle glowing overlay ===== */
.stApp::before {
    content: "";
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    background: radial-gradient(circle at 20% 20%, rgba(0,255,255,0.08), transparent),
                radial-gradient(circle at 80% 80%, rgba(255,0,255,0.08), transparent);
    z-index: -1;
}

/* ===== Headings ===== */
h1 {
    font-size: 3.2em;
    font-weight: 900;
    letter-spacing: 1px;
}

h2, h3 {
    color: #00f5d4;
}

/* ===== Buttons ===== */
div.stButton > button {
    background: linear-gradient(135deg, #00f5d4, #00c2ff);
    color: black;
    border-radius: 12px;
    font-weight: bold;
    padding: 10px 24px;
    border: none;
    transition: 0.3s;
}

div.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0px 0px 15px rgba(0,245,212,0.6);
}

/* ===== Glass Cards ===== */
.card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(0, 245, 212, 0.2);
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 18px;
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0px 10px 25px rgba(0,245,212,0.2);
}
/* ===== FIX METRIC VALUE COLOR ===== */
[data-testid="stMetricValue"] {
    color: white !important;
    font-weight: 800;
    font-size: 1.6em;
}

/* Optional: make label slightly brighter */
[data-testid="stMetricLabel"] {
    color: #b0c4de !important;
}
/* ===== Metrics Styling ===== */
[data-testid="stMetric"] {
    background: rgba(255,255,255,0.05);
    border-radius: 12px;
    padding: 12px;
    backdrop-filter: blur(10px);
}

/* ===== Text Muted ===== */
p {
    color: #b0c4de;
}

/* ===== Divider ===== */
hr {
    border: none;
    height: 1px;
    background: linear-gradient(to right, transparent, #00f5d4, transparent);
}

</style>
""", unsafe_allow_html=True)

# ===================== main =====================
st.markdown("""
<div style='text-align:center; padding: 70px 0 40px 0;'>
    <p style='color:#00f5d4; letter-spacing:6px; font-size:13px;'>CAPSTONE PROJECT · DATA SCIENCE</p>
    <h1>
        Disaster<span style='color:#00f5d4;'>Fin</span>
    </h1>
    <p style='font-size:1.15em; max-width:600px; margin:0 auto;'>
        Analyzing how global natural disasters influence Indian stock markets
        using <b>data science</b>, <b>statistical analysis</b>, and <b>machine learning</b>.
    </p>
</div>
""", unsafe_allow_html=True)

# ===================== METRICS =====================
st.markdown("<br>", unsafe_allow_html=True)

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("📊 Companies", "16")
c2.metric("🌍 Disasters", "23+")
c3.metric("📅 Years", "2001–2023")
c4.metric("🏭 Sectors", "7")
c5.metric("🤖 Models", "2")

st.markdown("<br>")
st.markdown("---")

# ===================== PROBLEM =====================
st.header("📌 Problem Statement")

st.markdown("""
Natural disasters create large-scale economic disruptions. But how do they affect 
**specific companies and sectors** in the Indian stock market?

Can we **predict the impact before it happens?**

This project explores these questions using:
- 📊 Real stock price data  
- 🌍 Historical disaster events  
- 📈 Exploratory data analysis  
- 🤖 Machine learning models  
""")

st.markdown("---")

# ===================== NAVIGATION =====================
st.header("🗺️ Navigate the App")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class='card'>
        <h3>📖 About</h3>
        <p>Understand the methodology — data collection, feature engineering,
        and how impact levels are classified.</p>
    </div>

    <div class='card'>
        <h3>📊 Dashboard</h3>
        <p>Visual overview — disaster impact trends, sector-wise resilience,
        and company-level comparisons.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card'>
        <h3>🔍 EDA</h3>
        <p>Deep analysis — correlations, hypothesis testing, volatility patterns,
        and outlier detection.</p>
    </div>

    <div class='card'>
        <h3>🤖 ML Model</h3>
        <p>Random Forest models with evaluation metrics and a live prediction tool
        to simulate disaster scenarios.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ===================== DATA SOURCES =====================
st.header("📂 Data Sources")

col1, col2, col3 = st.columns(3)

col1.markdown("""
<div class='card'>
<b>🌍 Disaster Data</b><br><br>
Collected from Wikipedia and global disaster records.
</div>
""", unsafe_allow_html=True)

col2.markdown("""
<div class='card'>
<b>📈 Stock Data</b><br><br>
Fetched using yfinance API for NSE-listed companies.
</div>
""", unsafe_allow_html=True)

col3.markdown("""
<div class='card'>
<b>🧠 Final Dataset</b><br><br>
Engineered dataset combining disasters with stock price changes.
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ===================== TEAM =====================
st.header("👥 Team")
st.markdown("""
<div class='card'>
Geetanjali, Srushti, Shradha, Shravani
</div>
""", unsafe_allow_html=True)