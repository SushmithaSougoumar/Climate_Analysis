import streamlit as st
import pandas as pd

def upload_dataset():
    uploaded_file = st.file_uploader("Upload Climate Dataset (CSV)", type=["csv"])
    if uploaded_file:
        df = pd.read_csv(uploaded_file)
        st.write("### Dataset Preview")
        st.dataframe(df.head())
        return df
    return None
