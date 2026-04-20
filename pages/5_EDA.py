import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from scipy import stats

# ─────────────────────────────────────────────
# PAGE CONFIG & STYLING
# ─────────────────────────────────────────────
st.set_page_config(page_title="EDA | DisasterFin", layout="wide")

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
}
.stApp {
    background-image: radial-gradient(circle at 20% 20%, rgba(0,255,255,0.07), transparent),
                      radial-gradient(circle at 80% 80%, rgba(255,0,255,0.07), transparent);
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# LOAD DATA
# ─────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/final_optimized_dataset.csv")
    df["Disaster_Date"] = pd.to_datetime(df["Disaster_Date"])
    df["Year"] = df["Disaster_Date"].dt.year
    return df

df = load_data()

# ─────────────────────────────────────────────
# TITLE
# ─────────────────────────────────────────────
st.title("🔬 Exploratory Data Analysis")
st.markdown("Deep dive into how natural disasters affect Indian stock markets.")
st.markdown("---")

# ─────────────────────────────────────────────
# DATASET OVERVIEW
# ─────────────────────────────────────────────
st.header("📋 Dataset Overview")

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Records", len(df))
c2.metric("Companies", df["Company"].nunique())
c3.metric("Disasters", df["Disaster"].nunique())
c4.metric("Sectors", df["Sector"].nunique())
c5.metric("Year Range", f"{df['Year'].min()}–{df['Year'].max()}")

st.dataframe(df.head(10), width="stretch")
st.dataframe(df[["Before_Price","After_Price","Change (%)"]].describe().round(2), width="stretch")

st.markdown("---")

# ─────────────────────────────────────────────
# DISTRIBUTION
# ─────────────────────────────────────────────
st.header("📊 Distribution Analysis")

col1, col2 = st.columns(2)

with col1:
    fig = px.histogram(df, x="Change (%)", nbins=40, title="Stock Change Distribution")
    st.plotly_chart(fig, width="stretch")

with col2:
    impact_counts = df["Impact"].value_counts().reset_index()
    impact_counts.columns = ["Impact", "Count"]
    fig = px.pie(impact_counts, names="Impact", values="Count", hole=0.4)
    st.plotly_chart(fig, width="stretch")

# Normality
stat, p = stats.shapiro(df["Change (%)"].dropna())
st.info(f"Shapiro Test → p-value = {p:.4f} → {'Normal' if p > 0.05 else 'Not Normal'}")

st.markdown("---")

# ─────────────────────────────────────────────
# SECTOR ANALYSIS
# ─────────────────────────────────────────────
st.header("🏭 Sector Analysis")

sector_avg = df.groupby("Sector")["Change (%)"].mean().reset_index()

fig = px.bar(sector_avg, x="Sector", y="Change (%)", title="Avg Change by Sector")
st.plotly_chart(fig, width="stretch")

resilience = df.groupby("Sector").agg({
    "Change (%)": ["mean", "std"],
    "Impact": lambda x: round((x == "High").sum() / len(x) * 100, 1),
    "Disaster": "count"
}).reset_index()

resilience.columns = [
    "Sector",
    "Avg_Change",
    "Std_Change",
    "High_Impact_%",
    "Total_Events"
]

resilience["Resilience Score"] = (
    (resilience["Avg_Change"] - resilience["Avg_Change"].min()) /
    (resilience["Avg_Change"].max() - resilience["Avg_Change"].min())
) * 100

st.dataframe(resilience.round(2), width="stretch")

st.markdown("---")

# ─────────────────────────────────────────────
# DISASTER TYPE
# ─────────────────────────────────────────────
st.header("🌪️ Disaster Type")

type_avg = df.groupby("Type")["Change (%)"].mean().reset_index()
fig = px.bar(type_avg, x="Type", y="Change (%)")
st.plotly_chart(fig, width="stretch")

st.markdown("---")

# ─────────────────────────────────────────────
# CORRELATION
# ─────────────────────────────────────────────
st.header("🔥 Correlation")

df_enc = df.copy()
df_enc["Type_enc"] = pd.factorize(df["Type"])[0]
df_enc["Sector_enc"] = pd.factorize(df["Sector"])[0]
df_enc["Impact_enc"] = df["Impact"].map({"Low":0,"Medium":1,"High":2})

corr = df_enc[["Type_enc","Sector_enc","Before_Price","After_Price","Change (%)","Impact_enc","Year"]].corr()

fig = px.imshow(corr, text_auto=True)
st.plotly_chart(fig, width="stretch")

st.markdown("---")

# ─────────────────────────────────────────────
# OUTLIERS
# ─────────────────────────────────────────────
st.header("⚠️ Outliers")

df["Z"] = np.abs(stats.zscore(df["Change (%)"].dropna()))
outliers = df[df["Z"] > 2]

fig = go.Figure()
fig.add_trace(go.Scatter(x=df["Disaster_Date"], y=df["Change (%)"], mode="markers"))
fig.add_trace(go.Scatter(x=outliers["Disaster_Date"], y=outliers["Change (%)"], mode="markers"))
st.plotly_chart(fig, width="stretch")

st.dataframe(outliers.head(10), width="stretch")

st.markdown("---")

# ─────────────────────────────────────────────
# HYPOTHESIS TESTING (T-TEST ONLY - IMPROVED)
# ─────────────────────────────────────────────
st.header("🧪 Hypothesis Testing")

st.markdown("""
### 📌 Objective
To check whether **high-impact disasters** affect stock prices differently compared to other disasters.
""")

st.markdown("""
### 🧠 Hypotheses

- **H₀ (Null Hypothesis):**  
  There is **no significant difference** in stock price change between high-impact disasters and other disasters.

- **H₁ (Alternative Hypothesis):**  
  There **is a significant difference** in stock price change between high-impact disasters and other disasters.
""")

# Split data
high = df[df["Impact"] == "High"]["Change (%)"]
others = df[df["Impact"] != "High"]["Change (%)"]

# Perform T-test
t_stat, p_val = stats.ttest_ind(high, others, equal_var=False)

# Show sample sizes
c1, c2 = st.columns(2)
c1.metric("High Impact Samples", len(high))
c2.metric("Other Samples", len(others))

# Show means
c3, c4 = st.columns(2)
c3.metric("Avg Change (High Impact)", f"{high.mean():.2f}%")
c4.metric("Avg Change (Others)", f"{others.mean():.2f}%")

st.markdown("---")

# Show test results
st.subheader("📊 T-Test Results")

r1, r2 = st.columns(2)
r1.metric("T-Statistic", round(t_stat, 4))
r2.metric("P-Value", round(p_val, 4))

st.markdown("---")

# Interpretation
st.subheader("📈 Interpretation")

if p_val < 0.05:
    st.success(f"""
    ✅ **Result: Reject H₀**

    Since the p-value ({p_val:.4f}) is less than 0.05,  
    there is a **statistically significant difference** between the two groups.

    👉 This means high-impact disasters **do affect stock prices differently**.
    """)
else:
    st.warning(f"""
    ⚠️ **Result: Fail to Reject H₀**

    Since the p-value ({p_val:.4f}) is greater than 0.05,  
    there is **no statistically significant difference**.

    👉 This means high-impact disasters **do not show a strong distinct effect** compared to others.
    """)

# Visual comparison
st.subheader("📉 Visual Comparison")

compare_df = pd.DataFrame({
    "Group": ["High Impact", "Others"],
    "Average Change (%)": [high.mean(), others.mean()]
})

fig = px.bar(compare_df, x="Group", y="Average Change (%)",
             color="Group",
             title="Average Stock Change Comparison")

st.plotly_chart(fig, width="stretch")