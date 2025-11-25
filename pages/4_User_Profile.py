import os
import streamlit as st
import pandas as pd

st.set_page_config(page_title="User Profile", page_icon="👤")

LOG_FILE = os.path.join("data", "prediction_logs.csv")

st.title("👤 User Profile")

# Check login
if "user" not in st.session_state or st.session_state["user"] is None:
    st.warning("Please login from the Welcome page to view your profile.")
    st.stop()

user = st.session_state["user"]

# -------------------------
# Basic Info
# -------------------------
st.subheader("Basic Information")

col1, col2 = st.columns(2)

with col1:
    st.write(f"**Username:** {user['username']}")
    st.write(f"**Full Name:** {user['full_name'] or '-'}")

with col2:
    st.write(f"**Email:** {user['email'] or '-'}")
    st.write(f"**Role:** {user['role']}")

st.markdown("---")

# -------------------------
# Activity Summary
# -------------------------
st.subheader("📊 Activity Summary")

if not os.path.exists(LOG_FILE):
    st.info("No prediction activity found.")
    st.stop()

df = pd.read_csv(LOG_FILE)

if "Username" not in df.columns:
    st.error("Prediction logs missing 'Username' field!")
    st.stop()

user_logs = df[df["Username"] == user["username"]]

total_preds = len(user_logs)
st.metric("Total Predictions", total_preds)

if total_preds > 0:
    last_time = user_logs["Timestamp"].iloc[-1]
    st.write(f"**Last Prediction:** {last_time}")

    st.markdown("### Recent Predictions (Last 5)")
    st.dataframe(user_logs.tail(5))
else:
    st.info("You haven't made any predictions yet.")
