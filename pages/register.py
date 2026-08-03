import streamlit as st
from auth.auth import register_user
from theme import load_theme

st.set_page_config(page_title="Register", page_icon="📝")

load_theme()

st.title("📝 Create Account")

with st.form("register_form"):

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    confirm = st.text_input("Confirm Password", type="password")

    submit = st.form_submit_button("Register")

if submit:

    if name.strip() == "" or email.strip() == "" or password.strip() == "":
        st.warning("Please fill all fields.")

    elif password != confirm:
        st.error("Passwords do not match.")

    else:

        success, message = register_user(name, email, password)

        if success:
            st.success("✅ Account created successfully!")

        else:
            st.error(message)