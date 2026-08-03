import streamlit as st
from planner.planner import generate_study_plan
from datetime import date
from database.analytics import increment_planner
from theme import load_theme

st.set_page_config(
    page_title="Study Planner",
    page_icon="📅",
    layout="wide"
)

load_theme()

st.title("📅 AI Study Planner")

if st.button("🏠 Home", use_container_width=True):
    st.switch_page("pages/Dashboard.py")

st.divider()

st.write("Create your personalized study timetable.")

subject = st.text_input(
    "📘 Subject"
)

from datetime import date

exam_date = st.date_input(
    "📅 Exam Date",
    value=date.today()
)

hours = st.slider(
    "⏰ Study Hours Per Day",
    1,
    10,
    3
)

if st.button("Generate Study Plan", use_container_width=True):

    if subject == "":
        st.warning("Please enter a subject.")
    else:

        with st.spinner("Creating your study plan..."):

            plan = generate_study_plan(
                subject,
                exam_date,
                hours
            )
            increment_planner(st.session_state["user_id"])
        st.success("Study Plan Generated!")

        st.markdown(plan)