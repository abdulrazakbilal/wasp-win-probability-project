import streamlit as st
import pandas as pd
import joblib

# Load model
xgb_model = joblib.load("models/xgboost_model.pkl")
scaler = joblib.load("models/scaler.pkl")

st.set_page_config(page_title="WASP Predictor", layout="centered")

st.title("🏏 IPL Win Probability Predictor (WASP Model)")
st.write("Enter current match situation to calculate real-time win probability.")

st.sidebar.header("Match Input")

target = st.sidebar.number_input("Target Score", min_value=1, step=1)
cum_runs = st.sidebar.number_input("Current Score", min_value=0, step=1)
cum_wickets = st.sidebar.number_input("Wickets Lost", min_value=0, max_value=10)
overs_bowled = st.sidebar.number_input("Overs Bowled", min_value=0.0, max_value=20.0, step=0.1)

balls_bowled = int(overs_bowled * 6)
runs_remaining = target - cum_runs
balls_remaining = 120 - balls_bowled
overs_remaining = balls_remaining / 6 if balls_remaining > 0 else 0
wickets_in_hand = 10 - cum_wickets

crr = cum_runs / overs_bowled if overs_bowled > 0 else 0
rrr = runs_remaining / overs_remaining if overs_remaining > 0 else 0

input_data = pd.DataFrame([{
    "cum_runs": cum_runs,
    "cum_wickets": cum_wickets,
    "wickets_in_hand": wickets_in_hand,
    "target": target,
    "runs_remaining": runs_remaining,
    "balls_bowled": balls_bowled,
    "balls_remaining": balls_remaining,
    "overs_bowled": overs_bowled,
    "overs_remaining": overs_remaining,
    "crr": crr,
    "rrr": rrr
}])

if st.sidebar.button("Predict Win Probability"):
    win_prob = xgb_model.predict_proba(input_data)[0][1] * 100

    st.subheader("📊 Win Probability Analysis")

    st.metric("Chasing Win Probability", f"{win_prob:.2f}%")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("CRR", f"{crr:.2f}")
    col2.metric("RRR", f"{rrr:.2f}")
    col3.metric("Runs Left", f"{runs_remaining}")
    col4.metric("Balls Left", f"{balls_remaining}")
