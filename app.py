import streamlit as st
from theme import load_theme

load_theme()

st.set_page_config(
    page_title="AI Study Companion",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI Study Companion")

st.write("""
Welcome to your AI-powered learning platform.

### Features
- 🤖 AI Chatbot
- 📄 PDF Notes
- 📝 Quiz Generator
- 📅 Study Planner
- 📷 Image Question Solver
- 📊 Performance Analytics

Use the **Pages** menu on the left to:
- Register a new account
- Login
- Access your Dashboard
""")

col1, col2 = st.columns(2)

with col1:
    if st.button("🔐 Login", use_container_width=True):
        st.switch_page("pages/login.py")

with col2:
    if st.button("📝 Register", use_container_width=True):
        st.switch_page("pages/register.py")