#_Model.py
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    classification_report, confusion_matrix,
    mean_squared_error, mean_absolute_error, r2_score
)

# ─────────────────────────────────────────────
# PAGE CONFIG & STYLING
# ─────────────────────────────────────────────
st.set_page_config(page_title="ML Model | DisasterFin", layout="wide")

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
}
.stApp {
    background-image: radial-gradient(circle at 20% 20%, rgba(0,255,255,0.07), transparent),
                      radial-gradient(circle at 80% 80%, rgba(255,0,255,0.07), transparent);
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# LOAD & PREPARE DATA
# ─────────────────────────────────────────────
@st.cache_data
def load_and_prepare():
    df = pd.read_csv("data/final_optimized_dataset.csv")
    df["Disaster_Date"] = pd.to_datetime(df["Disaster_Date"])
    df["Year"]  = df["Disaster_Date"].dt.year
    df["Month"] = df["Disaster_Date"].dt.month

    le_type   = LabelEncoder()
    le_sector = LabelEncoder()
    le_impact = LabelEncoder()

    df["Type_enc"]   = le_type.fit_transform(df["Type"])
    df["Sector_enc"] = le_sector.fit_transform(df["Sector"])
    df["Impact_enc"] = le_impact.fit_transform(df["Impact"])   # High=0, Low=1, Medium=2

    return df, le_type, le_sector, le_impact

df, le_type, le_sector, le_impact = load_and_prepare()

FEATURES      = ["Type_enc", "Sector_enc", "Year", "Month", "Before_Price"]
TARGET_CLASS  = "Impact_enc"   # classification
TARGET_REG    = "Change (%)"   # regression

X = df[FEATURES]
y_cls = df[TARGET_CLASS]
y_reg = df[TARGET_REG]

X_train, X_test, yc_train, yc_test = train_test_split(X, y_cls, test_size=0.2, random_state=42)
_,        _,      yr_train, yr_test = train_test_split(X, y_reg, test_size=0.2, random_state=42)

# ─────────────────────────────────────────────
# TRAIN MODELS (cached so they don't retrain)
# ─────────────────────────────────────────────
@st.cache_resource
def train_models(X_tr, yc_tr, yr_tr):
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_tr, yc_tr)

    reg = RandomForestRegressor(n_estimators=100, random_state=42)
    reg.fit(X_tr, yr_tr)

    lr = LinearRegression()
    lr.fit(X_tr, yr_tr)

    return clf, reg, lr

clf, reg, lr = train_models(X_train, yc_train, yr_train)

# ─────────────────────────────────────────────
# TITLE
# ─────────────────────────────────────────────
st.title("🤖 Predictive ML Models")
st.markdown("Two models trained on disaster + company data: **Impact Classifier** and **Price Change Regressor**.")
st.markdown("---")

# ─────────────────────────────────────────────
# MODEL 1 — CLASSIFICATION (Impact Level)
# ─────────────────────────────────────────────
st.header("🎯 Model 1 — Impact Level Classifier (Random Forest)")
st.markdown("Predicts whether a disaster will cause **High / Medium / Low** impact on a stock.")

yc_pred = clf.predict(X_test)
cv_scores = cross_val_score(clf, X, y_cls, cv=5, scoring="accuracy")

# Metrics row
m1, m2, m3, m4 = st.columns(4)
m1.metric("Test Accuracy",     f"{(yc_pred == yc_test).mean()*100:.1f}%")
m2.metric("CV Accuracy (5-fold)", f"{cv_scores.mean()*100:.1f}%")
m3.metric("CV Std Dev",        f"±{cv_scores.std()*100:.1f}%")
m4.metric("Training Samples",  len(X_train))

col1, col2 = st.columns(2)

# Confusion matrix
with col1:
    labels = le_impact.classes_
    cm = confusion_matrix(yc_test, yc_pred)
    fig = px.imshow(
        cm,
        x=labels, y=labels,
        color_continuous_scale="teal",
        title="Confusion Matrix",
        text_auto=True,
        labels=dict(x="Predicted", y="Actual")
    )
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", font_color="#cdd8f0")
    st.plotly_chart(fig, use_container_width=True)

# Feature importance
with col2:
    fi = pd.DataFrame({
        "Feature"   : ["Disaster Type","Sector","Year","Month","Before Price"],
        "Importance": clf.feature_importances_
    }).sort_values("Importance", ascending=True)

    fig = px.bar(
        fi, x="Importance", y="Feature",
        orientation="h",
        color="Importance",
        color_continuous_scale=["#5b6af8","#00f5d4"],
        title="Feature Importance — Classifier"
    )
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#cdd8f0")
    st.plotly_chart(fig, use_container_width=True)

# Classification report
st.markdown("#### 📋 Classification Report")
report = classification_report(yc_test, yc_pred, target_names=le_impact.classes_, output_dict=True)
report_df = pd.DataFrame(report).T.round(2)
st.dataframe(report_df, use_container_width=True)

st.markdown("---")

# ─────────────────────────────────────────────
# MODEL 2 — REGRESSION (Change %)
# ─────────────────────────────────────────────
st.header("📈 Model 2 — Stock Change (%) Regressor (Random Forest)")
st.markdown("Predicts the **exact percentage change** in stock price after a disaster.")

yr_pred_rf = reg.predict(X_test)
yr_pred_lr = lr.predict(X_test)

rmse_rf = np.sqrt(mean_squared_error(yr_test, yr_pred_rf))
mae_rf  = mean_absolute_error(yr_test, yr_pred_rf)
r2_rf   = r2_score(yr_test, yr_pred_rf)

rmse_lr = np.sqrt(mean_squared_error(yr_test, yr_pred_lr))
mae_lr  = mean_absolute_error(yr_test, yr_pred_lr)
r2_lr   = r2_score(yr_test, yr_pred_lr)

# Metrics comparison table
st.markdown("#### 📊 Model Performance Comparison")
perf = pd.DataFrame({
    "Model"  : ["Random Forest Regressor", "Linear Regression (baseline)"],
    "R² Score": [round(r2_rf,4), round(r2_lr,4)],
    "RMSE"   : [round(rmse_rf,4), round(rmse_lr,4)],
    "MAE"    : [round(mae_rf,4), round(mae_lr,4)],
})
st.dataframe(perf, use_container_width=True, hide_index=True)

col1, col2 = st.columns(2)

# Actual vs Predicted (RF)
with col1:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=yr_test.values, y=yr_pred_rf,
        mode="markers",
        marker=dict(color="#00f5d4", size=7, opacity=0.6),
        name="RF Predictions"
    ))
    mn = min(yr_test.min(), yr_pred_rf.min())
    mx = max(yr_test.max(), yr_pred_rf.max())
    fig.add_trace(go.Scatter(
        x=[mn,mx], y=[mn,mx],
        mode="lines",
        line=dict(color="#ff4d6d", dash="dash"),
        name="Perfect Prediction"
    ))
    fig.update_layout(
        title=f"Actual vs Predicted Change (%) — RF  |  R²={r2_rf:.3f}",
        xaxis_title="Actual", yaxis_title="Predicted",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#cdd8f0"
    )
    st.plotly_chart(fig, use_container_width=True)

# Residuals
with col2:
    residuals = yr_test.values - yr_pred_rf
    fig = px.histogram(
        x=residuals, nbins=30,
        color_discrete_sequence=["#5b6af8"],
        title="Residuals Distribution (RF Regressor)",
        labels={"x":"Residual (Actual − Predicted)"}
    )
    fig.add_vline(x=0, line_dash="dash", line_color="#ff4d6d")
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#cdd8f0")
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ─────────────────────────────────────────────
# LIVE PREDICTION TOOL
# ─────────────────────────────────────────────
st.header("🔮 Live Prediction Tool")
st.markdown("Input a scenario and get a real-time prediction from both models.")

col1, col2, col3 = st.columns(3)

with col1:
    p_sector = st.selectbox("Select Sector", sorted(df["Sector"].unique()))
    p_type   = st.selectbox("Select Disaster Type", sorted(df["Type"].unique()))

with col2:
    p_year   = st.slider("Year", 2001, 2030, 2024)
    p_month  = st.slider("Month", 1, 12, 6)

with col3:
    p_price  = st.number_input("Stock Price Before Disaster (₹)", min_value=1.0, value=500.0, step=10.0)

if st.button("🚀 Run Prediction"):

    # Encode inputs safely
    def safe_encode(encoder, value):
        if value in encoder.classes_:
            return encoder.transform([value])[0]
        else:
            return 0  # fallback to first class

    t_enc = safe_encode(le_type,   p_type)
    s_enc = safe_encode(le_sector, p_sector)

    input_row = pd.DataFrame([[t_enc, s_enc, p_year, p_month, p_price]], columns=FEATURES)

    pred_impact_enc = clf.predict(input_row)[0]
    pred_impact     = le_impact.inverse_transform([pred_impact_enc])[0]
    pred_change     = reg.predict(input_row)[0]
    pred_after      = round(p_price * (1 + pred_change/100), 2)

    # Probabilities
    proba = clf.predict_proba(input_row)[0]
    proba_dict = dict(zip(le_impact.classes_, proba))

    st.markdown("### 📊 Prediction Results")

    r1, r2, r3, r4 = st.columns(4)
    r1.metric("Predicted Impact",       pred_impact)
    r2.metric("Predicted Change (%)",   f"{pred_change:.2f}%")
    r3.metric("Predicted After Price",  f"₹{pred_after}")
    r4.metric("Price Difference",       f"₹{round(pred_after - p_price, 2)}")

    # Probability bar
    st.markdown("#### Confidence of Impact Classification")
    prob_df = pd.DataFrame({
        "Impact": list(proba_dict.keys()),
        "Probability": [round(v*100,1) for v in proba_dict.values()]
    })
    color_map = {"High":"#ff4d6d","Medium":"#ffb830","Low":"#7fff6e"}
    fig = px.bar(
        prob_df, x="Impact", y="Probability",
        color="Impact", color_discrete_map=color_map,
        title="Prediction Confidence (%)",
        text="Probability"
    )
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="#cdd8f0")
    st.plotly_chart(fig, use_container_width=True)

    # Risk message
    if pred_impact == "High":
        st.error(f"🔴 HIGH RISK — Expected drop of ~{abs(pred_change):.1f}%. Caution advised.")
    elif pred_impact == "Medium":
        st.warning(f"🟡 MODERATE RISK — Expected change of {pred_change:.1f}%. Monitor closely.")
    else:
        st.success(f"🟢 LOW RISK — Expected change of {pred_change:.1f}%. Stock likely resilient.")
