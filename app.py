import streamlit as st
import pandas as pd
import pickle
import datetime

st.set_page_config(page_title="Sales Forecasting App", layout="wide")

# -----------------------------------------
# Load Model & Features
# -----------------------------------------
model = pickle.load(open("model.pkl", "rb"))
feature_names = pickle.load(open("features.pkl", "rb"))

# Load dataset for dropdowns
df = pd.read_csv(r"data/raw_dataset.csv")

st.title("📊 Advanced Sales Forecasting Web App")
st.write("Use this upgraded app to forecast product sales using advanced industry-level features.")

# -----------------------------------------
# Sidebar Inputs
# -----------------------------------------

st.sidebar.header("🛒 Input Parameters")

store_raw = st.sidebar.selectbox("Select Store ID", sorted(df["Store ID"].unique()))
product_raw = st.sidebar.selectbox("Select Product ID", sorted(df["Product ID"].unique()))

# Convert S001 → 1
store = int("".join(filter(str.isdigit, store_raw)))
product = int("".join(filter(str.isdigit, product_raw)))

# Basic Inputs
price = st.sidebar.number_input("Price", min_value=1.0)
discount = st.sidebar.number_input("Discount (%)", min_value=0, max_value=100)
inventory = st.sidebar.number_input("Inventory Level", min_value=0)
demand = st.sidebar.number_input("Demand Forecast", min_value=0)
competitor = st.sidebar.number_input("Competitor Pricing", min_value=1.0)

category = st.sidebar.selectbox("Category", df["Category"].unique())
region = st.sidebar.selectbox("Region", df["Region"].unique())
weather = st.sidebar.selectbox("Weather Condition", df["Weather Condition"].unique())
season = st.sidebar.selectbox("Seasonality", df["Seasonality"].unique())
holiday = st.sidebar.selectbox("Holiday/Promotion", df["Holiday/Promotion"].unique())

# -----------------------------------------
# Advanced Features Inputs
# -----------------------------------------

st.sidebar.subheader("🕒 Time-Based Features")

date_input = st.sidebar.date_input("Select Date", datetime.date.today())
month = date_input.month
day_of_week = date_input.weekday()
is_weekend = 1 if day_of_week >= 5 else 0
quarter = (month - 1) // 3 + 1
week_of_year = date_input.isocalendar()[1]
is_holiday_num = 1 if str(holiday).lower() == "yes" else 0

# Weather Detailed
st.sidebar.subheader("🌦️ Weather Details")
temperature = st.sidebar.number_input("Temperature (°C)", min_value=-10.0, max_value=50.0, value=25.0)
rainfall = st.sidebar.number_input("Rainfall (mm)", min_value=0.0, value=0.0)
humidity = st.sidebar.number_input("Humidity (%)", min_value=10.0, max_value=100.0, value=50.0)

# Store Features
st.sidebar.subheader("🏬 Store Features")
store_footfall = st.sidebar.number_input("Store Footfall", min_value=0, value=100)
store_rating = st.sidebar.slider("Store Rating", 1.0, 5.0, 4.0)
staff_count = st.sidebar.number_input("Staff Count", min_value=1, value=10)

# Product Attributes
st.sidebar.subheader("📦 Product Attributes")
product_rating = st.sidebar.slider("Product Rating", 1.0, 5.0, 4.0)
manufacturing_cost = st.sidebar.number_input("Manufacturing Cost", min_value=1.0, value=50.0)
shelf_space = st.sidebar.number_input("Shelf Space (sq ft)", min_value=1.0, value=5.0)

# Marketing / Promotion
st.sidebar.subheader("📢 Marketing & Promotion")
ad_budget = st.sidebar.number_input("Advertisement Budget", min_value=0, value=1000)
promo_intensity = st.sidebar.slider("Promotion Intensity (0-10)", 0, 10, 5)
social_engagement = st.sidebar.number_input("Social Media Engagement", min_value=0, value=500)

# Customer Behavior
st.sidebar.subheader("👥 Customer Behavior")
repeat_customer = st.sidebar.slider("Repeat Customer Rate (%)", 0, 100, 30)
sentiment = st.sidebar.slider("Customer Sentiment Score (1-5)", 1.0, 5.0, 3.5)

# Lag / Rolling Features
st.sidebar.subheader("⏳ Lag Features")
lag_14 = st.sidebar.number_input("lag_14", min_value=0, value=0)
lag_30 = st.sidebar.number_input("lag_30", min_value=0, value=0)
rolling_14 = st.sidebar.number_input("rolling_14", min_value=0.0, value=0.0)
rolling_30 = st.sidebar.number_input("rolling_30", min_value=0.0, value=0.0)

# -----------------------------------------
# Prepare Data Row
# -----------------------------------------

input_dict = {
    "Price": price,
    "Discount": discount,
    "Inventory Level": inventory,
    "Units Ordered": 0,
    "Demand Forecast": demand,
    "Competitor Pricing": competitor,
    "Store_ID_num": store,
    "Product_ID_num": product,

    # Time Features
    "Month": month,
    "Day_of_Week": day_of_week,
    "Is_Weekend": is_weekend,
    "Quarter": quarter,
    "Week_of_Year": week_of_year,
    "Is_Holiday_Num": is_holiday_num,

    # Weather
    "Temperature": temperature,
    "Rainfall": rainfall,
    "Humidity": humidity,

    # Store
    "Store_Footfall": store_footfall,
    "Store_Rating": store_rating,
    "Staff_Count": staff_count,

    # Product
    "Product_Rating": product_rating,
    "Manufacturing_Cost": manufacturing_cost,
    "Shelf_Space": shelf_space,

    # Marketing
    "Advertisement_Budget": ad_budget,
    "Promotion_Intensity": promo_intensity,
    "Social_Media_Engagement": social_engagement,

    # Customer
    "Repeat_Customer_Rate": repeat_customer,
    "Customer_Sentiment_Score": sentiment,

    # Lag Features
    "lag_14": lag_14,
    "lag_30": lag_30,
    "rolling_14": rolling_14,
    "rolling_30": rolling_30,
}

# Convert to DataFrame
df_single = pd.DataFrame([input_dict])

# One-hot encoding category inputs
df_single['Category_' + category] = 1
df_single['Region_' + region] = 1
df_single['Weather Condition_' + weather] = 1
df_single['Seasonality_' + season] = 1

# Ensure all model columns exist
for col in feature_names:
    if col not in df_single.columns:
        df_single[col] = 0

df_single = df_single[feature_names]

# -----------------------------------------
# Prediction
# -----------------------------------------

st.subheader("📈 Predicted Sales")

if st.sidebar.button("Predict Sales"):
    prediction = model.predict(df_single)[0]
    st.success(f"Predicted Units Sold: {prediction:.2f}")

# -----------------------------------------
# Bar Chart
# -----------------------------------------

st.subheader("📊 Units Sold - Historical Trend")

df_filtered = df[(df['Store ID'] == store_raw) & (df['Product ID'] == product_raw)]

if len(df_filtered) > 0:
    df_filtered = df_filtered.sort_values(by="Date")
    chart_data = df_filtered[['Date', 'Units Sold']].set_index('Date')
    st.line_chart(chart_data)
else:
    st.info("No historical data available for this combination.")
