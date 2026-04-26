import streamlit as st

# ===================== PAGE CONFIG =====================
st.set_page_config(page_title="About | DisasterFin", layout="wide")

# ===================== CUSTOM CSS =====================
st.markdown("""
<style>

/* ===== Background ===== */
.stApp {
    background: linear-gradient(135deg, #0a0f1c, #0f2027, #1a2a3a);
    color: #e6f1ff;
    font-family: 'Segoe UI', sans-serif;
}

/* ===== Glow overlay ===== */
.stApp::before {
    content: "";
    position: fixed;
    width: 100%;
    height: 100%;
    background: radial-gradient(circle at 20% 20%, rgba(0,255,255,0.08), transparent),
                radial-gradient(circle at 80% 80%, rgba(255,0,255,0.08), transparent);
    z-index: -1;
}

/* ===== Headings ===== */
h1 {
    font-size: 2.8em;
    font-weight: 800;
}

h2, h3 {
    color: #00f5d4;
}

/* ===== Glass Cards ===== */
.card {
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(0,245,212,0.2);
    border-radius: 16px;
    padding: 25px;
    margin-bottom: 20px;
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0px 10px 25px rgba(0,245,212,0.2);
}

/* ===== Text ===== */
p, li {
    color: #b0c4de;
    font-size: 1.05em;
}

/* ===== Divider ===== */
hr {
    border: none;
    height: 1px;
    background: linear-gradient(to right, transparent, #00f5d4, transparent);
}

</style>
""", unsafe_allow_html=True)

# ===================== HEADER =====================
st.markdown("""
<div style='text-align:center; padding: 50px 0 30px 0;'>
    <h1>📘 About <span style='color:#00f5d4;'>DisasterFin</span></h1>
    <p style='max-width:600px; margin:auto;'>
        Understanding how global disasters influence stock market behavior using
        data science and machine learning.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ===================== WHAT IS PROJECT =====================
st.markdown("""
<div class='card'>
<h3>🔍 What is this project?</h3>
<p>
This project integrates <b>stock market data</b> with <b>natural disaster events</b>
to analyze how unexpected global crises affect financial markets.
</p>
<ul>
<li>📈 Historical stock price data</li>
<li>🌍 Global disaster event records</li>
<li>📊 Data-driven analysis techniques</li>
</ul>
</div>
""", unsafe_allow_html=True)

# ===================== METHODOLOGY =====================
st.markdown("""
<div class='card'>
<h3>⚙️ Methodology</h3>

<p>We follow a structured event-based analysis approach:</p>

<ol>
<li>Identify a disaster event and its date</li>
<li>Extract stock prices before and after the event</li>
<li>Calculate percentage change in stock price</li>
<li>Classify the impact level</li>
</ol>

<p><b>Impact Classification:</b></p>
<ul>
<li>🔴 <b>High</b> → Significant change</li>
<li>🟡 <b>Medium</b> → Moderate change</li>
<li>🟢 <b>Low</b> → Minimal or no change</li>
</ul>

</div>
""", unsafe_allow_html=True)

# ===================== WHY USEFUL =====================
st.markdown("""
<div class='card'>
<h3>💡 Why is this useful?</h3>

<ul>
<li>📊 <b>Investors</b> can assess risk during global crises</li>
<li>🏢 <b>Companies</b> can evaluate sector resilience</li>
<li>📉 <b>Analysts</b> can identify patterns in market reactions</li>
<li>🤖 <b>Data Scientists</b> can build predictive models</li>
</ul>

</div>
""", unsafe_allow_html=True)

# ===================== EXTRA INSIGHT =====================
st.markdown("""
<div class='card'>
<h3>🚀 Key Insight</h3>

<p>
Not all disasters affect markets equally. The impact varies based on:
</p>

<ul>
<li>🌍 Location of the disaster</li>
<li>🏭 Sector exposure</li>
<li>📉 Market sentiment</li>
<li>⏳ Duration of impact</li>
</ul>

<p>
This project helps uncover these hidden relationships using data.
</p>

</div>
""", unsafe_allow_html=True)