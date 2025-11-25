import streamlit as st
import pandas as pd
import pickle
import datetime
import plotly.express as px

# ------------------------------------------------
# Page Config
# ------------------------------------------------
st.set_page_config(page_title="Sales Forecasting Premium", layout="wide")


# === CUSTOM BACKGROUND COLOR ===
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-color: #f5f7fa !important;  /* हलका light grey-blue premium background */
}

[data-testid="stSidebar"] {
    background-color: #ffffff !important; /* Sidebar clean white */
    border-right: 1px solid #e0e0e0 !important;
}
</style>
"""

st.markdown(page_bg, unsafe_allow_html=True)


# ------------- LOGIN PROTECTION -------------
if "user" not in st.session_state or st.session_state["user"] is None:
    st.warning("🔒 Please login from 'welcome app' page to use this page.")
    st.stop()
# --------------------------------------------

# ----------------- LOAD DATA ----------------
model = pickle.load(open("model.pkl", "rb"))
feature_names = pickle.load(open("features.pkl", "rb"))
df = pd.read_csv("data/raw_dataset.csv")

if not pd.api.types.is_datetime64_any_dtype(df["Date"]):
    df["Date"] = pd.to_datetime(df["Date"])

# ---------------- PAGE HEADER ----------------
st.markdown(
    """
    <h1 style="text-align:center;">📊 Premium Sales Forecasting Dashboard</h1>
    <p style="text-align:center; font-size:18px; color:gray;">Modern analytics + interactive forecasting</p>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------
# SIDEBAR INPUTS
# ------------------------------------------------
st.sidebar.markdown("## 🛠 Input Parameters")

store_raw = st.sidebar.selectbox("Select Store ID", sorted(df["Store ID"].unique()))
product_raw = st.sidebar.selectbox("Select Product ID", sorted(df["Product ID"].unique()))

store = int("".join(filter(str.isdigit, store_raw)))
product = int("".join(filter(str.isdigit, product_raw)))

price = st.sidebar.number_input("Price", min_value=1.0)
discount = st.sidebar.number_input("Discount (%)", 0, 100)
inventory = st.sidebar.number_input("Inventory Level", 0)
demand = st.sidebar.number_input("Demand Forecast", 0)
competitor = st.sidebar.number_input("Competitor Pricing", min_value=1.0)

category = st.sidebar.selectbox("Category", df["Category"].unique())
region = st.sidebar.selectbox("Region", df["Region"].unique())
weather = st.sidebar.selectbox("Weather Condition", df["Weather Condition"].unique())
season = st.sidebar.selectbox("Seasonality", df["Seasonality"].unique())
holiday = st.sidebar.selectbox("Holiday/Promotion", df["Holiday/Promotion"].unique())

# TIME FEATURES
date_input = st.sidebar.date_input("Select Date", datetime.date.today())
month = date_input.month
day_of_week = date_input.weekday()
is_weekend = 1 if day_of_week >= 5 else 0
quarter = (month - 1) // 3 + 1
week_of_year = date_input.isocalendar()[1]
is_holiday_num = 1 if str(holiday).lower() == "yes" else 0

# --------------------------------------------
# PREPARE INPUT DATAFRAME
# --------------------------------------------
input_dict = {
    "Price": price,
    "Discount": discount,
    "Inventory Level": inventory,
    "Units Ordered": 0,
    "Demand Forecast": demand,
    "Competitor Pricing": competitor,
    "Store_ID_num": store,
    "Product_ID_num": product,

    "Month": month,
    "Day_of_Week": day_of_week,
    "Is_Weekend": is_weekend,
    "Quarter": quarter,
    "Week_of_Year": week_of_year,
    "Is_Holiday_Num": is_holiday_num,
}

df_single = pd.DataFrame([input_dict])

df_single['Category_' + category] = 1
df_single['Region_' + region] = 1
df_single['Weather Condition_' + weather] = 1
df_single['Seasonality_' + season] = 1

for col in feature_names:
    if col not in df_single:
        df_single[col] = 0

df_single = df_single[feature_names]

# ------------------------------------------------
# LAYOUT → LEFT (Prediction) + RIGHT (Chart)
# ------------------------------------------------
left, right = st.columns([1, 2])

# ------------------ LEFT CARD ------------------
with left:
    st.markdown(
        """
        <div style="
            background:white;
            padding:25px;
            border-radius:15px;
            box-shadow:0px 4px 12px rgba(0,0,0,0.1);
        ">
        """,
        unsafe_allow_html=True
    )

    st.subheader("🔮 Sales Prediction")

    if st.button("Predict"):
        pred = model.predict(df_single)[0]
        st.success(f"**Predicted Units Sold:** {pred:.2f}")

    st.markdown("</div>", unsafe_allow_html=True)

# ------------------ RIGHT CARD ------------------
with right:
    st.markdown(
        """
        <div style="
            background:white;
            padding:25px;
            border-radius:15px;
            box-shadow:0px 4px 12px rgba(0,0,0,0.1);
        ">
        """,
        unsafe_allow_html=True
    )

    st.subheader("📈 Historical Sales Trend")

    df_filtered = df[(df["Store ID"] == store_raw) & (df["Product ID"] == product_raw)]

    if len(df_filtered) > 0:
        df_filtered = df_filtered.sort_values(by="Date")
        df_filtered["7-Day MA"] = df_filtered["Units Sold"].rolling(7).mean()

        melted = df_filtered.melt(
            id_vars="Date",
            value_vars=["Units Sold", "7-Day MA"],
            var_name="Metric",
            value_name="Value"
        )

        fig = px.line(
            melted,
            x="Date",
            y="Value",
            color="Metric",
            markers=True,
            title=f"Store {store_raw} | Product {product_raw}",
        )

        fig.update_layout(
            template="plotly_white",
            hovermode="x unified",
            margin=dict(l=10, r=10, t=50, b=10),
            height=450
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No historical data available.")

    st.markdown("</div>", unsafe_allow_html=True)
