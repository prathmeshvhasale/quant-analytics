import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

from backend.resample import get_resampled_data
from backend.analytics import (
    compute_hedge_ratio,
    compute_spread,
    compute_zscore,
    compute_rolling_correlation,
    compute_adf_test
)
from backend.alerts import check_zscore_alert

# -----------------------------
# Streamlit Page Config
# -----------------------------
st.set_page_config(page_title="Quant Analytics Dashboard", layout="wide")
st.title("📈 Real-Time Quant Analytics Dashboard")

# -----------------------------
# Sidebar Controls
# -----------------------------
st.sidebar.header("Controls")

symbol1 = st.sidebar.selectbox("Symbol 1", ["BTCUSDT", "ETHUSDT"])
symbol2 = st.sidebar.selectbox("Symbol 2", ["ETHUSDT", "BTCUSDT"])

timeframe = st.sidebar.selectbox(
    "Timeframe",
    {
        "1 Second": "1s",
        "1 Minute": "1min",
        "5 Minute": "5min"
    }.items(),
    format_func=lambda x: x[0]
)[1]

rolling_window = st.sidebar.slider("Rolling Window", 5, 50, 30)
alert_threshold = st.sidebar.slider("Z-Score Alert Threshold", 0.5, 5.0, 2.0)

# -----------------------------
# Auto Refresh
# -----------------------------
st_autorefresh(interval=500, key="datarefresh")


# -----------------------------
# Load Data
# -----------------------------
df1 = get_resampled_data(symbol1, timeframe)
df2 = get_resampled_data(symbol2, timeframe)

if df1.empty or df2.empty:
    st.warning("Waiting for sufficient data...")
    st.stop()

price1 = df1["close"]
price2 = df2["close"]

# -----------------------------
# Analytics
# -----------------------------
beta = compute_hedge_ratio(price1, price2)
spread = compute_spread(price1, price2, beta)
zscore = compute_zscore(spread)
rolling_corr = compute_rolling_correlation(price1, price2, rolling_window)
adf_result = compute_adf_test(spread)

# -----------------------------
# ALERTS
# -----------------------------
alert = check_zscore_alert(zscore, alert_threshold)
if alert:
    st.warning(alert["message"])

# -----------------------------
# METRICS
# -----------------------------
col1, col2, col3, col4 = st.columns(4)
col1.metric("Hedge Ratio (β)", f"{beta:.2f}")
col2.metric("Latest Z-Score", f"{zscore.iloc[-1]:.2f}")
col3.metric("ADF p-value", "N/A" if adf_result["p_value"] is None else f"{adf_result['p_value']:.4f}")
col4.metric("Rolling Corr", "N/A" if rolling_corr.dropna().empty else f"{rolling_corr.dropna().iloc[-1]:.2f}")

# -----------------------------
# PRICE CHART
# -----------------------------
price_fig = go.Figure()
price_fig.add_trace(go.Scatter(x=df1.index, y=df1["close"], name=symbol1))
price_fig.add_trace(go.Scatter(x=df2.index, y=df2["close"], name=symbol2))
price_fig.update_layout(title="Price Chart", height=400)

# -----------------------------
# SPREAD CHART
# -----------------------------
spread_fig = go.Figure()
spread_fig.add_trace(go.Scatter(x=spread.index, y=spread, name="Spread"))
spread_fig.update_layout(title="Spread", height=300)

# -----------------------------
# Z-SCORE CHART
# -----------------------------
z_fig = go.Figure()
z_fig.add_trace(go.Scatter(x=zscore.index, y=zscore, name="Z-Score"))
z_fig.add_hline(y=alert_threshold, line_dash="dash", line_color="red")
z_fig.add_hline(y=-alert_threshold, line_dash="dash", line_color="red")
z_fig.update_layout(title="Z-Score", height=300)

# -----------------------------
# CORRELATION CHART
# -----------------------------
corr_fig = go.Figure()
corr_fig.add_trace(go.Scatter(x=rolling_corr.index, y=rolling_corr, name="Rolling Correlation"))
corr_fig.update_layout(title="Rolling Correlation", height=300)

# -----------------------------
# DISPLAY CHARTS
# -----------------------------
st.plotly_chart(price_fig, use_container_width=True)
st.plotly_chart(spread_fig, use_container_width=True)
st.plotly_chart(z_fig, use_container_width=True)
st.plotly_chart(corr_fig, use_container_width=True)

# -----------------------------
# CSV EXPORT
# -----------------------------
export_df = pd.DataFrame({
    "price1": price1,
    "price2": price2,
    "spread": spread,
    "zscore": zscore
}).dropna()

st.download_button(
    label="📥 Download Analytics CSV",
    data=export_df.to_csv().encode("utf-8"),
    file_name="analytics_output.csv",
    mime="text/csv"
)
