import streamlit as st
import pandas as pd
from theme import load_theme

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)

load_theme()

if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()

st.title("📊 Learning Analytics")

if st.button("🏠 Home", use_container_width=True):
    st.switch_page("pages/Dashboard.py")

st.divider()

st.write("Track your AI Study Companion usage.")

st.divider()

# ---------- Sample Statistics ---------- #

pdf_count = st.session_state.get("pdf_count", 0)
chat_count = st.session_state.get("chat_count", 0)
quiz_count = st.session_state.get("quiz_count", 0)
notes_count = st.session_state.get("notes_count", 0)
planner_count = st.session_state.get("planner_count", 0)
question_count = st.session_state.get("question_count", 0)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📄 PDFs", pdf_count)

with col2:
    st.metric("🤖 AI Chats", chat_count)

with col3:
    st.metric("📝 Notes", notes_count)

col4, col5, col6 = st.columns(3)

with col4:
    st.metric("📝 Quizzes", quiz_count)

with col5:
    st.metric("📅 Study Plans", planner_count)

with col6:
    st.metric("❓ Questions", question_count)

st.divider()

st.subheader("📈 Module Usage")

chart_data = pd.DataFrame(
    {
        "Modules": [
            "PDF",
            "Chat",
            "Quiz",
            "Notes",
            "Planner",
            "Questions"
        ],
        "Usage": [
            pdf_count,
            chat_count,
            quiz_count,
            notes_count,
            planner_count,
            question_count
        ]
    }
)

st.bar_chart(
    chart_data.set_index("Modules")
)

st.divider()

st.subheader("🏆 Achievements")

total = (
    pdf_count
    + chat_count
    + quiz_count
    + notes_count
    + planner_count
    + question_count
)

if total == 0:
    st.info("Start using the application to unlock achievements!")

elif total < 10:
    st.success("🥉 Beginner Learner")

elif total < 25:
    st.success("🥈 Active Learner")

elif total < 50:
    st.success("🥇 Advanced Learner")

else:
    st.success("👑 AI Study Master")

st.divider()

st.subheader("📌 Progress")

progress = min(total / 50, 1.0)

st.progress(progress)

st.write(f"Overall Progress: **{int(progress*100)}%**")