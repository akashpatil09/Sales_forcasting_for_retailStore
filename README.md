📊 Sales Forecasting System for Retail Stores

A Machine Learning–based web application that predicts future retail sales using historical data. The system includes an interactive Streamlit interface with admin and user panels for real-time forecasting and history tracking.

🚀 Technologies Used

Python, Pandas, NumPy, Scikit-Learn

Random Forest Regressor (ML Model)

Streamlit for UI

Matplotlib/Seaborn for visualization

Pickle for model storage

🧠 Model Overview

Cleaned & processed dataset

Feature Engineering: Date features, seasonality, category, holiday flag

Trained using Random Forest

Evaluated using MAE, RMSE, R²

Saved as model.pkl & features.pkl

🌐 Application Features

Welcome Page

Admin Panel (login, dashboard, prediction history)

User Panel (login, sales prediction form)

Auto prediction history saving

▶️ How to Run
pip install -r requirements.txt
streamlit run welcome_app.py

🎯 Purpose

Provides accurate sales predictions to support business planning, inventory management, and decision-making.