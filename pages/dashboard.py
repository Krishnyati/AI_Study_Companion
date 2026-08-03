import streamlit as st
from database.analytics import get_analytics
from theme import load_theme

st.set_page_config(
    page_title="Dashboard",
    page_icon="🏠",
    layout="wide"
)
load_theme()

if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()

st.title("🎓 AI Study Companion")

st.markdown(f"""
## 👋 Welcome, {st.session_state['name']}

Your personal AI learning assistant.

Study smarter, revise faster and track your progress.
""")

st.divider()

analytics = get_analytics(st.session_state["user_id"])

if analytics:
    pdf_count, quiz_count, chat_count, notes_count, planner_count = analytics
else:
    pdf_count = quiz_count = chat_count = notes_count = planner_count = 0

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📄 PDFs", pdf_count)

with col2:
    st.metric("📝 Quizzes", quiz_count)

with col3:
    st.metric("🤖 AI Chats", chat_count)

col4, col5 = st.columns(2)

with col4:
    st.metric("📝 Notes", notes_count)

with col5:
    st.metric("📅 Study Plans", planner_count)

st.write("---")

st.subheader("📚 Study Tools")

col1, col2 = st.columns(2)

with col1:

    if st.button("🤖 Open AI Chatbot"):
        st.switch_page("pages/AI_Chat.py")

    if st.button("📄 Open PDF Assistant"):
        st.switch_page("pages/PDF_Assistant.py")

    if st.button("📝 Open Quiz Generator"):
        st.switch_page("pages/PDF_Assistant.py")

with col2:

    if st.button("📅 Open Study Planner"):
        st.switch_page("pages/Study_Planner.py")

    if st.button("📝 Open Notes Generator"):
        st.switch_page("pages/Notes_Generator.py")

    if st.button("❓ Open Important Questions"):
        st.switch_page("pages/Important_Questions.py")

    if st.button("📊 View Analytics"):
        st.switch_page("pages/Analytics.py")

st.sidebar.title("👤 Student Profile ")

st.sidebar.write(f"👋 {st.session_state['name']}")
st.sidebar.write(st.session_state["email"])

if st.sidebar.button("🚪 Logout"):

    st.session_state.clear()
    st.switch_page("app.py")