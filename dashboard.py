import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go

API_BASE = "http://127.0.0.1:8000"

st.set_page_config(layout="wide")

st.title("🏏 IPL Match Intelligence System")
st.write("Win Probability + WPA + Tactical Bowler Recommendation + Match Replay")

# =========================================================
# SIDEBAR INPUTS
# =========================================================

st.sidebar.header("Match State Input")

current_score = st.sidebar.number_input("Current Score", value=150)
balls_remaining = st.sidebar.number_input("Balls Remaining", value=24)
wickets = st.sidebar.number_input("Wickets Fallen", value=5)
runs_required = st.sidebar.number_input("Runs Required", value=31)
current_rr = st.sidebar.number_input("Current Run Rate", value=8.5)
required_rr = st.sidebar.number_input("Required Run Rate", value=7.75)
phase = st.sidebar.selectbox("Phase", [1, 2], index=1)

match_payload = {
    "current_score": current_score,
    "balls_remaining": balls_remaining,
    "wickets": wickets,
    "runs_required": runs_required,
    "current_rr": current_rr,
    "required_rr": required_rr,
    "phase": phase
}

# =========================================================
# WIN PROBABILITY
# =========================================================

st.header("📊 Win Probability")

if st.button("Calculate Win Probability"):

    try:
        response = requests.post(f"{API_BASE}/predict", json=match_payload)

        if response.status_code == 200:
            prob = response.json()["win_probability"] * 100

            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=prob,
                title={'text': "Win Probability (%)"},
                gauge={'axis': {'range': [0, 100]}}
            ))

            fig.update_layout(template="plotly_dark")
            st.plotly_chart(fig, use_container_width=True)

        else:
            st.error("API Error: Internal Server Error")

    except Exception as e:
        st.error(f"Connection Error: {e}")

# =========================================================
# WPA SECTION
# =========================================================

st.header("⚡ Win Probability Added (WPA)")

st.subheader("Simulate After Ball")

after_score = st.number_input("After Ball Score", value=current_score + 6)
after_balls = st.number_input("After Ball Balls Remaining", value=balls_remaining - 1)
after_wickets = st.number_input("After Ball Wickets", value=wickets)

if st.button("Calculate WPA"):

    try:
        wpa_payload = {
            "before_state": match_payload,
            "after_state": {
                "current_score": after_score,
                "balls_remaining": after_balls,
                "wickets": after_wickets,
                "runs_required": max(0, runs_required - (after_score - current_score)),
                "current_rr": current_rr,
                "required_rr": required_rr,
                "phase": phase
            }
        }

        response = requests.post(f"{API_BASE}/wpa", json=wpa_payload)

        if response.status_code == 200:
            data = response.json()["wpa"]

            st.success(f"Before: {data['before_probability']*100:.2f}%")
            st.success(f"After: {data['after_probability']*100:.2f}%")
            st.success(f"WPA: {data['wpa']*100:.2f}%")

        else:
            st.error("API Error")

    except Exception as e:
        st.error(f"Connection Error: {e}")

# =========================================================
# BOWLER RECOMMENDATION
# =========================================================

st.header("🎯 Bowler Recommendation")

if st.button("Recommend Bowler"):

    try:
        bowler_payload = {
            **match_payload,
            "bowler_stats": [
                {
                    "bowler": "Bowler A",
                    "avg_impact": 0.02,
                    "economy_factor": 0.05,
                    "wicket_multiplier": 0.1
                },
                {
                    "bowler": "Bowler B",
                    "avg_impact": 0.03,
                    "economy_factor": 0.08,
                    "wicket_multiplier": 0.15
                },
                {
                    "bowler": "Bowler C",
                    "avg_impact": 0.01,
                    "economy_factor": 0.03,
                    "wicket_multiplier": 0.05
                }
            ]
        }

        response = requests.post(f"{API_BASE}/recommend-bowler", json=bowler_payload)

        if response.status_code == 200:
            data = response.json()

            df = pd.DataFrame(data)
            df["expected_win_probability"] *= 100

            st.dataframe(df)

        else:
            st.error("API Error")

    except Exception as e:
        st.error(f"Connection Error: {e}")

# =========================================================
# MATCH REPLAY TIMELINE
# =========================================================

st.header("📈 Match Replay Timeline")

match_id_input = st.number_input("Enter Match ID", value=1, step=1)

if st.button("Load Match Timeline"):

    try:
        response = requests.get(f"{API_BASE}/match-timeline/{match_id_input}")

        if response.status_code == 200:

            data = response.json()
            df = pd.DataFrame(data)

            df["ball_index"] = range(1, len(df) + 1)

            fig = go.Figure()

            fig.add_trace(go.Scatter(
                x=df["ball_index"],
                y=df["win_probability"] * 100,
                mode="lines",
                name="Win Probability (%)"
            ))

            # Wicket markers
            wicket_df = df[df["wickets"] > df["wickets"].shift(1).fillna(0)]

            fig.add_trace(go.Scatter(
                x=wicket_df["ball_index"],
                y=wicket_df["win_probability"] * 100,
                mode="markers",
                marker=dict(size=8),
                name="Wickets"
            ))

            fig.update_layout(
                title="Win Probability Timeline",
                xaxis_title="Ball Number",
                yaxis_title="Win Probability (%)",
                template="plotly_dark"
            )

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.error("API Error")

    except Exception as e:
        st.error(f"Connection Error: {e}")