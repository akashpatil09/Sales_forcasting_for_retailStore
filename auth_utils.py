import os
import pandas as pd

USERS_FILE = os.path.join("data", "users.csv")

def load_users():
    if not os.path.exists(USERS_FILE):
        df = pd.DataFrame(columns=["username", "password", "full_name", "email", "role"])
        df.to_csv(USERS_FILE, index=False)
        return df
    return pd.read_csv(USERS_FILE)

def save_users(df):
    df.to_csv(USERS_FILE, index=False)

def authenticate_user(username, password):
    df = load_users()
    user_row = df[(df["username"] == username) & (df["password"] == password)]
    if not user_row.empty:
        row = user_row.iloc[0]
        return {
            "username": row["username"],
            "full_name": row.get("full_name", ""),
            "email": row.get("email", ""),
            "role": row.get("role", "user"),
        }
    return None

def is_admin(user_dict):
    if not user_dict:
        return False
    return str(user_dict.get("role", "")).lower() == "admin"
