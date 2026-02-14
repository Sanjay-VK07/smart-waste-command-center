import streamlit as st
import pandas as pd
import os
import time

st.set_page_config(
    page_title="SmartWaste AI Command Center",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

body {
    background: radial-gradient(circle at top left,
        #0f172a, #111827, #000000);
    color: white;
    font-family: "Segoe UI", sans-serif;
}

.block-container {
    padding-top: 2rem;
}

.title-text {
    font-size: 52px;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(to right,
        #38bdf8, #a78bfa, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: rgba(255,255,255,0.65);
    margin-top: -12px;
}

.panel {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 22px;
    padding: 20px;
    backdrop-filter: blur(18px);
    box-shadow: 0px 0px 35px rgba(56,189,248,0.15);
    transition: 0.25s;
}

.panel:hover {
    transform: translateY(-6px);
    box-shadow: 0px 0px 55px rgba(167,139,250,0.35);
}

.metric {
    font-size: 34px;
    font-weight: 800;
    color: white;
}

.metric-label {
    font-size: 14px;
    color: rgba(255,255,255,0.65);
}

.alert {
    background: rgba(255,0,80,0.14);
    border-left: 6px solid #ff0055;
    padding: 12px;
    border-radius: 14px;
    margin-bottom: 12px;
    font-size: 15px;
}

.timer {
    display: inline-block;
    background: rgba(56,189,248,0.18);
    padding: 6px 12px;
    border-radius: 12px;
    font-weight: 700;
    margin-top: 6px;
}

hr {
    border: 0.5px solid rgba(255,255,255,0.1);
}

</style>
""", unsafe_allow_html=True)

st.markdown("<div class='title-text'>SmartWaste AI Command Center</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Real-Time Overflow Prediction + Dynamic Dispatch (Powered by Pathway)</div>", unsafe_allow_html=True)

st.write("")
st.write("")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class="panel">
        <div class="metric-label">🚨 Active Overflow Alerts</div>
        <div class="metric">LIVE</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="panel">
        <div class="metric-label">🚛 Trucks Active</div>
        <div class="metric">1</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="panel">
        <div class="metric-label">⛽ Fuel Saved (L)</div>
        <div class="metric">18.4</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class="panel">
        <div class="metric-label">🌍 CO₂ Reduced (kg)</div>
        <div class="metric">49.2</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.markdown("<hr>", unsafe_allow_html=True)

left, mid, right = st.columns([2.2, 1.5, 1.3])

with left:
    st.markdown("""
    <div class="panel">
        <h2>📍 Live Hotspot Map</h2>
        <p style="color:rgba(255,255,255,0.6)">
        Overflow bins appear automatically as events stream in.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.map(pd.DataFrame({
        "lat": [13.05, 13.07, 13.09],
        "lon": [80.25, 80.27, 80.29]
    }))

with mid:
    st.markdown("""
    <div class="panel">
        <h2>🚨 Live Overflow Alerts</h2>
        <p style="color:rgba(255,255,255,0.6)">
        Alerts update instantly from Pathway streaming pipeline.
        </p>
    </div>
    """, unsafe_allow_html=True)

    alerts_file = "data/output/alerts.jsonl"
    alert_box = st.empty()

with right:
    st.markdown("""
    <div class="panel">
        <h2>🤖 AI Assistant</h2>
        <p style="color:rgba(255,255,255,0.6)">
        Ask why rerouting happened or policy compliance.
        </p>
    </div>
    """, unsafe_allow_html=True)

    question = st.text_input("Ask SmartWaste AI:")

    if question:
        st.success("Mock Answer: Overflow bins must be cleared within 6 hours as per municipal rules.")

while True:
    if os.path.exists(alerts_file):
        try:
            df = pd.read_json(alerts_file, lines=True)

            with alert_box.container():
                for _, row in df.tail(5).iterrows():
                    st.markdown(f"""
                    <div class="alert">
                        <b>Bin:</b> {row.get("bin_id")} <br>
                        <b>Fill Level:</b> {row.get("fill_level")} % <br>
                        <span class="timer">
                        ⏳ Overflow in {round(row.get("overflow_in_min",0),1)} min
                        </span>
                    </div>
                    """, unsafe_allow_html=True)

        except:
            alert_box.info("Waiting for overflow alerts...")

    else:
        alert_box.warning("Run Pathway backend/main.py first.")

    time.sleep(2)