import streamlit as st
from important_questions.questions import generate_questions
from pdf_module.pdf_reader import extract_text
from database.analytics import increment_chat
from theme import load_theme

st.set_page_config(
    page_title="Important Questions",
    page_icon="❓",
    layout="wide"
)

load_theme()

if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()

st.title("❓ AI Important Questions Generator")

if st.button("🏠 Home", use_container_width=True):
    st.switch_page("pages/Dashboard.py")

st.divider()

st.write("Generate exam-oriented important questions from PDFs or pasted text.")

st.divider()

input_method = st.radio(
    "Choose Input",
    ["📄 Upload PDF", "✍️ Paste Text"],
    horizontal=True
)

text = ""

if input_method == "📄 Upload PDF":

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_file:

        text = extract_text(uploaded_file)

        st.success("✅ PDF Uploaded Successfully!")

else:

    text = st.text_area(
        "Paste your notes",
        height=250
    )

st.divider()

col1, col2 = st.columns(2)

with col1:

    question_type = st.selectbox(
        "Question Type",
        [
            "2 Marks",
            "5 Marks",
            "10 Marks",
            "Viva Questions",
            "Frequently Asked Questions"
        ]
    )

with col2:

    difficulty = st.selectbox(
        "Difficulty",
        [
            "Easy",
            "Medium",
            "Hard"
        ]
    )

num_questions = st.slider(
    "Number of Questions",
    5,
    30,
    10
)

if st.button("🚀 Generate Questions", use_container_width=True):

    if text.strip() == "":
        st.warning("Please upload a PDF or paste some text.")
        st.stop()

    with st.spinner("Generating Questions..."):

        questions = generate_questions(
            text,
            question_type,
            difficulty,
            num_questions
        )
        increment_chat(st.session_state["user_id"])
    st.success("✅ Questions Generated!")

    st.subheader("📚 Important Questions")

    st.markdown(questions)

    st.download_button(
        "⬇ Download TXT",
        questions,
        "Important_Questions.txt",
        "text/plain",
        use_container_width=True
    )