import streamlit as st

st.set_page_config(page_title="Admin Login | Sales Forecasting App", layout="wide")

def admin_login():
    st.title("🔐 Admin Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "admin123":
            st.session_state["admin_logged_in"] = True
            st.success("Login Successful! Go to sidebar → Admin Panel")
        else:
            st.error("Invalid Credentials")

admin_login()
