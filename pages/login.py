import streamlit as st
from auth.auth import login_user
from theme import load_theme

st.set_page_config(
    page_title="Login",
    page_icon="🔐"
)

load_theme()

st.title("🔐 Login")

with st.form("login_form"):

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    login = st.form_submit_button("Login")

if login:

    if email == "" or password == "":
        st.warning("Please enter Email and Password.")

    else:

        user = login_user(email, password)

        if user:

            st.session_state["logged_in"] = True
            st.session_state["user_id"] = user[0]
            st.session_state["name"] = user[1]
            st.session_state["email"] = user[2]

            st.success("Login Successful 🎉")
            st.switch_page("pages/Dashboard.py")

        else:
            st.error("Invalid Email or Password")