import streamlit as st
import pandas as pd
import os

USER_FILE = "users.csv"

def init_user_file():
    if not os.path.exists(USER_FILE):
        pd.DataFrame(columns=["username", "password"]).to_csv(USER_FILE, index=False)

def signup():
    st.subheader("📝 Sign Up")
    new_user = st.text_input("New Username")
    new_pass = st.text_input("New Password", type="password")

    if st.button("Create Account"):
        users = pd.read_csv(USER_FILE)

        if new_user in users["username"].values:
            st.error("Username already exists!")
        else:
            pd.DataFrame([[new_user, new_pass]], columns=["username", "password"]) \
                .to_csv(USER_FILE, mode='a', header=False, index=False)
            st.success("Account created! Please login.")

def login():
    st.subheader("🔐 Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        users = pd.read_csv(USER_FILE)
        if ((users["username"] == username) & (users["password"] == password)).any():
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid credentials")
