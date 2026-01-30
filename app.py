import streamlit as st
from modules import auth, data_upload, preprocess, visualize
import pandas as pd

st.set_page_config(page_title="Climate Analysis System", layout="wide")

# Session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

auth.init_user_file()

st.title("🌍 Interactive Climate Data Analysis System")

# ---------------- LOGIN FLOW ----------------
if not st.session_state.logged_in:
    option = st.radio("Select Option", ["Login", "Sign Up"])
    if option == "Login":
        auth.login()
    else:
        auth.signup()

# ---------------- DASHBOARD ----------------
else:
    st.sidebar.success("Logged In")

    # Upload dataset (MAIN PAGE TOP)
    df = data_upload.upload_dataset()

    if df is not None:

        # -------- SIDEBAR CONTROLS --------
        st.sidebar.header("⚙️ Analysis Controls")

        date_col = st.sidebar.selectbox("Date Column", df.columns)
        city_col = st.sidebar.selectbox("City Column", df.columns)
        temp_col = st.sidebar.selectbox("Temperature Column", df.columns)
        rain_col = st.sidebar.selectbox("Rainfall Column", df.columns)

        city = st.sidebar.selectbox("Select City", df[city_col].unique())

        # Convert numeric safely
        df[temp_col] = pd.to_numeric(df[temp_col], errors='coerce')
        df[rain_col] = pd.to_numeric(df[rain_col], errors='coerce')

        # Preprocess
        filtered_df = preprocess.preprocess_data(df, date_col, city_col, city)

        # -------- MAIN PAGE OUTPUT --------
        st.subheader(f"📊 Climate Analysis for {city}")

        visualize.plot_temperature(filtered_df, date_col, temp_col)
        visualize.plot_rainfall(filtered_df, date_col, rain_col)

    # Logout button in sidebar
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()
