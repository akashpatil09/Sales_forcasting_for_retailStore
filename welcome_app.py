import streamlit as st
import pandas as pd
import os
from auth_utils import authenticate_user, load_users, save_users

# ------------------------------------------------
# Page Config
# ------------------------------------------------
st.set_page_config(
    page_title="Welcome | Sales Forecasting ML System",
    layout="wide"
)

# ------------------------------------------------
# GLOBAL STYLES (Navbar, Background, Hide Sidebar)
# ------------------------------------------------
st.markdown(
    """
    <style>
    /* Hide default Streamlit sidebar on this page */
    [data-testid="stSidebar"] {
        display: none !important;
    }
    [data-testid="stAppViewContainer"] {
        margin-left: 0 !important;
    }

    /* Page background */
    body, [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at top left, #e0f2ff 0, #f7fbff 45%, #ffffff 100%);
    }

    /* Gradient Premium Navbar */
    .top-navbar {
        position: sticky;
        top: 0;
        z-index: 999;
        background: linear-gradient(90deg, #2563eb, #7c3aed);
        padding: 0.6rem 1.5rem;
        border-bottom-left-radius: 0;
        border-bottom-right-radius: 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.18);
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    .nav-left {
        color: #ffffff;
        font-weight: 700;
        font-size: 1.05rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .nav-project-tag {
        font-size: 0.75rem;
        background: rgba(15,23,42,0.3);
        padding: 2px 8px;
        border-radius: 999px;
    }
    .nav-right a {
        color: #e5e7eb;
        text-decoration: none;
        margin-left: 1.2rem;
        font-size: 0.9rem;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    .nav-right a:hover {
        color: #ffffff;
        text-shadow: 0 0 8px rgba(255,255,255,0.7);
    }

    /* Hero / main container */
    .hero-container {
        margin-top: 1.2rem;
        padding: 0.8rem 0.5rem 0.5rem 0.5rem;
    }

    .hero-card {
        border-radius: 18px;
        padding: 1.5rem 1.8rem;
        background: linear-gradient(135deg, rgba(37,99,235,0.09), rgba(124,58,237,0.04));
        box-shadow: 0 12px 30px rgba(15,23,42,0.12);
    }

    .hero-title {
        font-size: 2.0rem;
        font-weight: 800;
        background: linear-gradient(90deg, #1d4ed8, #7c3aed);
        -webkit-background-clip: text;
        color: transparent;
        margin-bottom: 0.4rem;
    }

    .hero-subtitle {
        font-size: 0.98rem;
        color: #4b5563;
        margin-bottom: 0.8rem;
    }

    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        background: #e0f2fe;
        color: #1d4ed8;
        border-radius: 999px;
        padding: 4px 10px;
        font-size: 0.78rem;
        font-weight: 600;
        margin-bottom: 0.4rem;
    }

    .feature-pill {
        display: inline-block;
        background: #f3f4ff;
        color: #4b5563;
        border-radius: 999px;
        padding: 4px 10px;
        font-size: 0.8rem;
        margin: 2px 4px 2px 0;
    }

    /* Login / Signup card */
    .center-box {
        max-width: 420px;
        margin: 0.5rem auto;
        padding: 22px 24px;
        border-radius: 16px;
        background-color: #ffffff;
        box-shadow: 0 10px 25px rgba(15,23,42,0.15);
        border: 1px solid #e5e7eb;
    }

    /* Section anchors spacing */
    .section-anchor {
        padding-top: 3.5rem;
        margin-top: -3.5rem;
    }

    /* Footer center text */
    .footer-center {
        text-align: center;
        font-size: 0.8rem;
        color: #6b7280;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ------------------------------------------------
# NAVBAR
# ------------------------------------------------
st.markdown(
    """
    <div class="top-navbar">
        <div class="nav-left">
            🛒 Sales Forecasting ML System
            <span class="nav-project-tag">       </span>
        </div>
        <div class="nav-right">
            <a href="#home">Home</a>
            <a href="#forecast">Forecast</a>
            <a href="#profile">Profile</a>
            <a href="#logs">Logs</a>
            <a href="#about">About</a>
            <a href="#contact">Contact</a>
            <a href="#help">Help</a>
            <a href="#adminlogin">Admin Login</a>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# ------------------------------------------------
# Session State Initialize
# ------------------------------------------------
if "user" not in st.session_state:
    st.session_state["user"] = None
if "show_signup" not in st.session_state:
    st.session_state["show_signup"] = False

# ------------------------------------------------
# TOP HERO SECTION (Home + BIG Forecast Button)
# ------------------------------------------------
st.markdown('<div id="home" class="section-anchor"></div>', unsafe_allow_html=True)

st.markdown('<div class="hero-container">', unsafe_allow_html=True)

col_left, col_right = st.columns([2.2, 1])

with col_left:
    st.markdown('<div class="hero-card">', unsafe_allow_html=True)

    st.markdown('<div class="hero-badge">⚡ AI-powered • Time-series Sales Forecasting</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-title">Predict Retail Sales with Confidence</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="hero-subtitle">'
        'Use Machine Learning to forecast <b>future sales</b> and take better decisions for '
        '<b>inventory, pricing, discounts, holidays & promotions.</b>'
        '</div>',
        unsafe_allow_html=True
    )

    # MAIN BIG FORECAST BUTTON (Option A)
    start_forecast = st.button("🚀 Start Sales Forecasting", use_container_width=True)

# Allow only if user login successfully
if start_forecast:
    if st.session_state["user"] is None:
        st.warning("⚠️ Please login first to access Sales Forecasting.")
    else:
        # open forecasting page
        try:
            st.switch_page("pages/1_Sales_Forecasting_App.py")
        except Exception:
            st.info("Go to **Sales Forecasting App** page from the left navigation in Streamlit.")

    st.write("")
    st.markdown(
        """
        <span class="feature-pill">📈 Store & Product-wise Forecasts</span>
        <span class="feature-pill">🌦 Season & Holiday Impact</span>
        <span class="feature-pill">💰 Price & Discount Analysis</span>
        <span class="feature-pill">📊 Historical Trend Insights</span>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    st.caption("Version 1.0.0 • Built with Python, Streamlit & Machine Learning")

    st.markdown("</div>", unsafe_allow_html=True)

with col_right:
    # Logo + optional illustration
    try:
        st.image("images/logo.png", width=200)
    except Exception:
        st.write("")

    # If you download some illustration as bg_welcome.jpg, you can also show:
    if os.path.exists("images/bg_welcome.jpg"):
        st.image("images/bg_welcome.jpg", caption="Smart Sales Forecasting for Retail Stores", use_container_width=True)

st.markdown("</div>", unsafe_allow_html=True)

st.write("---")

# ------------------------------------------------
# AUTHENTICATION CARD (Login / Signup)
# ------------------------------------------------
st.markdown("### 🔐 User Account")

if st.session_state["user"]:
    # Logged in
    user = st.session_state["user"]
    st.success(f"Logged in as: **{user.get('full_name') or user.get('username')}** ({user.get('role')})")

    if st.button("Logout", use_container_width=True):
        st.session_state["user"] = None
        st.rerun()

else:
    # Not logged in → Login / Signup UI
    if not st.session_state["show_signup"]:
        # LOGIN
        st.markdown("<div class='center-box'>", unsafe_allow_html=True)
        st.markdown("#### Login to Your Account")

        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")

        login_col1, login_col2 = st.columns(2)
        with login_col1:
            if st.button("Login", use_container_width=True):
                user = authenticate_user(username, password)
                if user:
                    st.session_state["user"] = user
                    st.success(f"Welcome, {user.get('full_name') or user.get('username')} 👋")
                    st.rerun()
                else:
                    st.error("Invalid username or password!")

        with login_col2:
            if st.button("Create New Account", use_container_width=True):
                st.session_state["show_signup"] = True
                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

    else:
        # SIGNUP
        st.markdown("<div class='center-box'>", unsafe_allow_html=True)
        st.markdown("#### 🆕 Create an Account")

        new_username = st.text_input("New Username", key="signup_username")
        new_password = st.text_input("New Password", type="password", key="signup_password")
        new_fullname = st.text_input("Full Name", key="signup_fullname")
        new_email = st.text_input("Email Address", key="signup_email")

        signup_col1, signup_col2 = st.columns(2)
        with signup_col1:
            if st.button("Register", use_container_width=True):
                users_df = load_users()

                if new_username in users_df["username"].values:
                    st.error("🚫 Username already exists!")
                elif new_username == "" or new_password == "":
                    st.error("🚫 Username & Password required!")
                else:
                    new_row = {
                        "username": new_username,
                        "password": new_password,
                        "full_name": new_fullname,
                        "email": new_email,
                        "role": "user"
                    }
                    users_df = pd.concat([users_df, pd.DataFrame([new_row])], ignore_index=True)
                    save_users(users_df)

                    st.success("🎉 Account created successfully! Please login.")
                    st.session_state["show_signup"] = False
                    st.rerun()

        with signup_col2:
            if st.button("Back to Login", use_container_width=True):
                st.session_state["show_signup"] = False
                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)

st.write("---")

# ------------------------------------------------
# FORECAST SECTION (Anchor for navbar)
# ------------------------------------------------
st.markdown('<div id="forecast" class="section-anchor"></div>', unsafe_allow_html=True)
st.subheader("📈 Forecasting Overview")

st.write(
    """
    The **Sales Forecasting App** uses your historical data, promotions, seasons and pricing
    to generate future demand predictions for each store & product.  

    Use the **“🚀 Start Sales Forecasting”** button at the top to jump into the main prediction module.
    """
)

# ------------------------------------------------
# PROFILE SECTION (Simple view + edit name/email)
# ------------------------------------------------
st.markdown('<div id="profile" class="section-anchor"></div>', unsafe_allow_html=True)
st.subheader("👤 User Profile")

if st.session_state["user"]:
    user = st.session_state["user"]
    st.caption("You can update basic profile information here.")

    new_full_name = st.text_input("Full Name", value=user.get("full_name", ""), key="profile_fullname")
    new_email = st.text_input("Email", value=user.get("email", ""), key="profile_email")

    if st.button("Save Profile Changes"):
        users_df = load_users()
        uname = user.get("username")

        if "username" in users_df.columns:
            mask = users_df["username"] == uname
            users_df.loc[mask, "full_name"] = new_full_name
            users_df.loc[mask, "email"] = new_email
            save_users(users_df)

            # Update session state
            user["full_name"] = new_full_name
            user["email"] = new_email
            st.session_state["user"] = user

            st.success("✅ Profile updated successfully!")
        else:
            st.error("users.csv does not have 'username' column!")

else:
    st.info("Login to view and edit your profile.")

# ------------------------------------------------
# LOGS SECTION (Simple Prediction Logs View)
# ------------------------------------------------
st.markdown('<div id="logs" class="section-anchor"></div>', unsafe_allow_html=True)
st.subheader("📜 Prediction Logs (Simple View)")

log_file = "data/prediction_logs.csv"
if os.path.exists(log_file):
    logs_df = pd.read_csv(log_file)
    if not logs_df.empty:
        st.write("Recent predictions:")
        st.dataframe(logs_df.tail(10), use_container_width=True)
    else:
        st.info("No predictions have been logged yet.")
else:
    st.info("Prediction log file not found yet. Run some predictions first.")

# ------------------------------------------------
# ABOUT / CONTACT / HELP Sections
# ------------------------------------------------
st.markdown('<div id="about" class="section-anchor"></div>', unsafe_allow_html=True)
st.subheader("ℹ️ About this Project")
st.write(
    """
    This **Sales Forecasting ML System** is an academic **Major Project** that demonstrates
    how Machine Learning can help retail businesses understand and predict future sales.  
    It is built using **Python, Streamlit and time-series forecasting techniques**.
    """
)

st.markdown('<div id="contact" class="section-anchor"></div>', unsafe_allow_html=True)
st.subheader("📬 Contact")
st.write(
    """
    **Developer:** Akash Patil  
    **Guide:** Dr. S. S. Gulvani  

    For any queries related to this project, please contact your project guide or developer.
    """
)

st.markdown('<div id="help" class="section-anchor"></div>', unsafe_allow_html=True)
st.subheader("❓ Help")
st.write(
    """
    - First, **create an account / login** from the User Account section.  
    - Then click on the **“🚀 Start Sales Forecasting”** button to open the prediction module.  
    - Use the **Prediction Logs** section to quickly review your latest forecasts.  
    - Update your **Profile** if you want to change your name or email.
    """
)

# ------------------------------------------------
# ADMIN LOGIN REDIRECT
# ------------------------------------------------
st.markdown('<div id="adminlogin" class="section-anchor"></div>', unsafe_allow_html=True)
st.subheader("🔐 Admin Login")

if st.button("Go to Admin Login Page"):
    try:
        st.switch_page("pages/3_Admin_Login.py")
    except Exception:
        st.error("Admin Login page not found! Please check filename.")


# ------------------------------------------------
# FOOTER SECTION
# ------------------------------------------------
st.markdown("---")
st.markdown(
    "<div class='footer-center'>© 2025 Sales Forecasting ML System • Academic Major Project</div>",
    unsafe_allow_html=True
)
