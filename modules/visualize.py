import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

def plot_temperature(df, date_col, temp_col):
    if df.empty:
        st.warning("No temperature data available.")
        return

    df[date_col] = pd.to_datetime(df[date_col])
    df[temp_col] = pd.to_numeric(df[temp_col], errors='coerce')
    df = df.sort_values(by=date_col)

    st.subheader("🌡 Temperature Trend")

    fig, ax = plt.subplots(figsize=(10,5))
    ax.plot(df[date_col], df[temp_col], marker='o', linestyle='-')
    ax.set_xlabel("Date")
    ax.set_ylabel("Temperature")
    ax.set_title("Temperature Over Time")
    plt.xticks(rotation=45)

    st.pyplot(fig)

def plot_rainfall(df, date_col, rain_col):
    if df.empty:
        st.warning("No rainfall data available.")
        return

    df[date_col] = pd.to_datetime(df[date_col])
    df[rain_col] = pd.to_numeric(df[rain_col], errors='coerce')
    df = df.sort_values(by=date_col)

    st.subheader("🌧 Rainfall Variation")

    fig, ax = plt.subplots(figsize=(10,5))
    ax.bar(df[date_col].astype(str), df[rain_col])
    ax.set_xlabel("Date")
    ax.set_ylabel("Rainfall")
    ax.set_title("Rainfall Over Time")
    plt.xticks(rotation=45)

    st.pyplot(fig)

