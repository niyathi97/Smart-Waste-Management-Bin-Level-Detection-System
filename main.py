import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Smart Waste Monitoring Dashboard",
    layout="wide"
)

st.title("🗑 Smart Waste Management & Bin Level Detection System")

file_path = "data/bin_logs.csv"

if os.path.exists(file_path):

    df = pd.read_csv(file_path)

    latest = df.iloc[-1]

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "📏 Distance",
            f"{latest['Distance_cm']} cm"
        )

    with col2:
        st.metric(
            "🗑 Fill Level",
            f"{latest['Fill_Percentage']} %"
        )

    with col3:
        st.metric(
            "🚨 Alert",
            latest['Alert']
        )

    st.subheader("Bin Status")
    st.success(latest["Bin_Status"])

    st.subheader("Fill Percentage Trend")
    st.line_chart(df["Fill_Percentage"])

    st.subheader("Distance Trend")
    st.line_chart(df["Distance_cm"])

    st.subheader("Recent Logs")
    st.dataframe(df.tail(10))

else:
    st.warning(
        "No data found. Run waste_monitor.py first."
    )