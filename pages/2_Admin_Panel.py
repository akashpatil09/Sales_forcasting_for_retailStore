import streamlit as st
import pandas as pd
import os

def admin_panel():

    # ADMIN LOGIN VERIFY
    if "admin_logged_in" not in st.session_state:
        st.warning("⚠ Please login first to access Admin Panel.")
        st.info("Go to sidebar → Admin Login")
        st.stop()

    # LOAD MAIN DATASET
    df = pd.read_csv("data/raw_dataset.csv")

    # =======================
    # DASHBOARD SUMMARY
    # =======================
    st.title("📊 Admin Dashboard")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Stores", df["Store ID"].nunique())
    with col2:
        st.metric("Total Products", df["Product ID"].nunique())
    with col3:
        st.metric("Total Records", len(df))

    st.markdown("---")

    # =======================
    # PRODUCT MANAGEMENT
    # =======================
    st.header("📦 Product Management")

    tab1, tab2 = st.tabs(["📦 Product List", "➕ Add / Delete Product"])

    # PRODUCT LIST
    with tab1:
        st.subheader("📦 All Products in Dataset")
        product_list = sorted(df["Product ID"].unique())
        st.write(f"**Total Products:** {len(product_list)}")
        st.dataframe(pd.DataFrame({"Product ID": product_list}))

    # ADD / DELETE PRODUCT
    with tab2:
        st.subheader("➕ Add New Product")
        new_product = st.text_input("Enter New Product ID (e.g., P011)")

        if st.button("Add Product"):
            if new_product in product_list:
                st.warning("This product already exists!")
            else:
                new_row = {
                    "Date": df["Date"].max(),
                    "Store ID": df["Store ID"].iloc[0],
                    "Product ID": new_product,
                    "Units Sold": 0,
                    "Category": df["Category"].iloc[0],
                    "Region": df["Region"].iloc[0],
                    "Weather Condition": df["Weather Condition"].iloc[0],
                    "Seasonality": df["Seasonality"].iloc[0],
                    "Holiday/Promotion": "No",
                }
                df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
                df.to_csv("data/raw_dataset.csv", index=False)
                st.success(f"Product {new_product} added successfully!")
                st.experimental_rerun()

        st.markdown("---")
        st.subheader("🗑 Delete Product")
        delete_id = st.selectbox("Select product to delete", product_list)

        if st.button("Delete Product"):
            df = df[df["Product ID"] != delete_id]
            df.to_csv("data/raw_dataset.csv", index=False)
            st.success(f"Product {delete_id} deleted successfully!")
            st.experimental_rerun()


    # =======================
    # STORE MANAGEMENT
    # =======================
    st.markdown("---")
    st.header("🏬 Store Management")

    tabS1, tabS2 = st.tabs(["🏬 Store List", "➕ Add / Delete Store"])

    # STORE LIST
    with tabS1:
        st.subheader("🏬 All Stores in Dataset")
        store_list = sorted(df["Store ID"].unique())
        st.write(f"**Total Stores:** {len(store_list)}")
        st.dataframe(pd.DataFrame({"Store ID": store_list}))

    # ADD / DELETE STORE
    with tabS2:
        st.subheader("➕ Add New Store")
        new_store = st.text_input("Enter New Store ID (e.g., S010)")

        if st.button("Add Store"):
            if new_store in store_list:
                st.warning("This store already exists!")
            else:
                new_row = {
                    "Date": df["Date"].max(),
                    "Store ID": new_store,
                    "Product ID": df["Product ID"].iloc[0],
                    "Units Sold": 0,
                    "Category": df["Category"].iloc[0],
                    "Region": df["Region"].iloc[0],
                    "Weather Condition": df["Weather Condition"].iloc[0],
                    "Seasonality": df["Seasonality"].iloc[0],
                    "Holiday/Promotion": "No",
                }
                df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
                df.to_csv("data/raw_dataset.csv", index=False)
                st.success(f"Store {new_store} added successfully!")
                st.experimental_rerun()

        st.markdown("---")
        st.subheader("🗑 Delete Store")
        delete_store_id = st.selectbox("Select store to delete", store_list)

        if st.button("Delete Store"):
            df = df[df["Store ID"] != delete_store_id]
            df.to_csv("data/raw_dataset.csv", index=False)
            st.success(f"Store {delete_store_id} deleted successfully!")
            st.experimental_rerun()


    # ============================
    # PREDICTION HISTORY
    # ============================
    # ============================
# PREDICTION HISTORY
# ============================
st.markdown("---")
st.header("📝 Prediction History / Logs")

log_path = "data/prediction_logs.csv"

if not os.path.exists(log_path):
    st.info("No prediction history available yet.")
else:
    # Read CSV safely (handle spaces/tabs)
    logs = pd.read_csv(log_path, sep=None, engine="python")

    # Clean column names
    logs.columns = logs.columns.str.strip()

    # Show columns to debug
    st.write("Columns Found:", logs.columns.tolist())

    # Check if required columns exist
    required_cols = ["Timestamp", "Store ID", "Product ID", "Prediction"]
    for col in required_cols:
        if col not in logs.columns:
            st.error(f"Column '{col}' missing in CSV file!")
            st.stop()

    # Summary Cards
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Predictions", len(logs))
    with col2:
        st.metric("Unique Stores", logs["Store ID"].nunique())
    with col3:
        st.metric("Unique Products", logs["Product ID"].nunique())
    with col4:
        st.metric("Latest Prediction", logs["Timestamp"].max())

    st.subheader("🔍 Filter Logs")

    # Filter by Store
    store_filter = st.selectbox("Filter by Store", ["All"] + sorted(logs["Store ID"].unique().tolist()))
    if store_filter != "All":
        logs = logs[logs["Store ID"] == store_filter]

    # Filter by Product
    product_filter = st.selectbox("Filter by Product", ["All"] + sorted(logs["Product ID"].unique().tolist()))
    if product_filter != "All":
        logs = logs[logs["Product ID"] == product_filter]

    st.dataframe(logs)

    st.download_button(
        label="📥 Download Logs as CSV",
        data=logs.to_csv(index=False),
        file_name="prediction_history.csv",
        mime="text/csv"
    )


# Load prediction logs
log_file = "data/prediction_logs.csv"

st.title("📄 Prediction History / Logs")

if not os.path.exists(log_file):
    st.error("Logs file not found!")
    st.stop()

df = pd.read_csv(log_file)

# Show columns found
st.write("### Columns Found:")
st.json(list(df.columns))

# -------------------------------
# USER FILTER (NEW FEATURE)
# -------------------------------
if "Username" in df.columns:
    user_list = df["Username"].unique().tolist()
    user_list.sort()

    selected_user = st.selectbox(
        "Filter by User",
        options=["All Users"] + user_list
    )

    if selected_user != "All Users":
        df = df[df["Username"] == selected_user]
else:
    st.error("Username column missing!")
    st.stop()

# Display filtered data
st.dataframe(df)

st.markdown("---")
st.header("👤 User Management")

users_file = "data/users.csv"

if not os.path.exists(users_file):
    st.error("users.csv not found!")
    st.stop()

users_df = pd.read_csv(users_file)

# Display users
st.subheader("Existing Users")
st.dataframe(users_df)

# -------------------------------
# Add New User
# -------------------------------
st.subheader("➕ Add New User")

new_username = st.text_input("Username")
new_password = st.text_input("Password")
new_fullname = st.text_input("Full Name")
new_email = st.text_input("Email")
new_role = st.selectbox("Role", ["user", "admin"])

if st.button("Add User"):
    if new_username == "" or new_password == "":
        st.error("Username and password are required!")
    else:
        # Check duplicate username
        if new_username in users_df["username"].values:
            st.error("User already exists!")
        else:
            new_row = {
                "username": new_username,
                "password": new_password,
                "full_name": new_fullname,
                "email": new_email,
                "role": new_role
            }
            users_df = pd.concat([users_df, pd.DataFrame([new_row])], ignore_index=True)
            users_df.to_csv(users_file, index=False)
            st.success("User Added Successfully!")
            st.rerun()

# -------------------------------
# Delete User
# -------------------------------
st.subheader("🗑 Delete User")

delete_username = st.selectbox("Select User to Delete", users_df["username"].tolist())

if st.button("Delete User"):
    users_df = users_df[users_df["username"] != delete_username]
    users_df.to_csv(users_file, index=False)
    st.success(f"User '{delete_username}' deleted successfully!")
    st.rerun()

# -------------------------------
# Edit User
# -------------------------------
st.subheader("✏ Edit User")

edit_username = st.selectbox("Select User to Edit", users_df["username"].tolist(), key="edit_user")

user_data = users_df[users_df["username"] == edit_username].iloc[0]

edit_fullname = st.text_input("Full Name", value=user_data["full_name"])
edit_email = st.text_input("Email", value=user_data["email"])
edit_password = st.text_input("Password", value=user_data["password"])
edit_role = st.selectbox("Role", ["user", "admin"], index=0 if user_data["role"] == "user" else 1)

if st.button("Save Changes"):
    users_df.loc[users_df["username"] == edit_username, "full_name"] = edit_fullname
    users_df.loc[users_df["username"] == edit_username, "email"] = edit_email
    users_df.loc[users_df["username"] == edit_username, "password"] = edit_password
    users_df.loc[users_df["username"] == edit_username, "role"] = edit_role

    users_df.to_csv(users_file, index=False)
    st.success("Changes Saved Successfully!")
    st.rerun()



# CALL FUNCTION
admin_panel()
