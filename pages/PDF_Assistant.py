import streamlit as st
from pdf_module.pdf_reader import extract_text
from pdf_module.summarizer import summarize_pdf
from pdf_module.pdf_chat import ask_pdf
from pdf_module.quiz import generate_quiz
from database.analytics import increment_pdf, increment_quiz, increment_chat
from theme import load_theme

st.set_page_config(
    page_title="PDF Assistant",
    page_icon="📄",
    layout="wide"
)

load_theme()

st.title("📄 AI PDF Study Assistant")

if st.button("🏠 Home", use_container_width=True):
    st.switch_page("pages/Dashboard.py")

st.divider()

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    text = extract_text(uploaded_file)

    st.session_state["pdf_text"] = text

    st.success("✅ PDF Uploaded Successfully")

    increment_pdf(st.session_state["user_id"])

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📖 PDF Content",
            "🤖 AI Summary",
            "💬 Chat with PDF",
            "📝 Quiz"
        ]
    )

    # -----------------------------
    # TAB 1 : PDF CONTENT
    # -----------------------------
    with tab1:

        st.subheader("📖 Extracted PDF Text")

        st.text_area(
            "Content",
            text,
            height=450
        )

    # -----------------------------
    # TAB 2 : SUMMARY
    # -----------------------------
    with tab2:

        st.subheader("🤖 AI Summary")

        if st.button("Generate AI Summary"):

            with st.spinner("Generating Summary..."):

                summary = summarize_pdf(text)

            st.success("Summary Generated")

            st.write(summary)

    # -----------------------------
    # TAB 3 : CHAT
    # -----------------------------
    with tab3:

        st.subheader("💬 Chat With PDF")

        if "pdf_messages" not in st.session_state:
            st.session_state.pdf_messages = []

        for msg in st.session_state.pdf_messages:

            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        question = st.chat_input("Ask anything from this PDF...")

        if question:

            st.session_state.pdf_messages.append(
                {
                    "role": "user",
                    "content": question
                }
            )

            with st.chat_message("user"):
                st.markdown(question)

            with st.chat_message("assistant"):

                with st.spinner("Thinking..."):

                    answer = ask_pdf(
                        st.session_state["pdf_text"],
                        question
                    )

                    increment_chat(st.session_state["user_id"])

                st.markdown(answer)

            st.session_state.pdf_messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            st.rerun()
                # -----------------------------
    # TAB 4 : QUIZ
    # -----------------------------
    with tab4:

        st.subheader("📝 AI Quiz Generator")

        # Store quiz
        if "quiz_data" not in st.session_state:
            st.session_state.quiz_data = None

        # Generate Quiz
        if st.button("🎯 Generate Quiz", use_container_width=True):

            with st.spinner("Generating Quiz..."):

                quiz = generate_quiz(
                    st.session_state["pdf_text"]
                 )

                increment_quiz(st.session_state["user_id"])

                st.session_state.quiz_data = quiz

        # Show Quiz
        if st.session_state.quiz_data is not None:

            quiz = st.session_state.quiz_data

            if not quiz:
                st.error("Unable to generate quiz.")
                st.stop()

            st.success(f"✅ {len(quiz)} Questions Generated")

            user_answers = {}

            for i, q in enumerate(quiz):

                st.markdown(f"## Question {i+1}")

                st.write(q["question"])

                options = [
                    f"A. {q['options']['A']}",
                    f"B. {q['options']['B']}",
                    f"C. {q['options']['C']}",
                    f"D. {q['options']['D']}"
                ]

                choice = st.radio(
                    "Choose one answer",
                    options,
                    key=f"question_{i}"
                )

                user_answers[i] = choice[0]

                st.divider()

            # Submit Quiz
            if st.button("✅ Submit Quiz", use_container_width=True):

                score = 0

                st.header("📊 Quiz Result")

                for i, q in enumerate(quiz):

                    correct = q["answer"]

                    if user_answers[i] == correct:
                        score += 1

                total = len(quiz)

                percentage = (score / total) * 100

                st.metric(
                    "Score",
                    f"{score}/{total}"
                )

                st.metric(
                    "Percentage",
                    f"{percentage:.2f}%"
                )

                if percentage >= 90:
                    st.balloons()
                    st.success("🏆 Excellent Performance!")

                elif percentage >= 70:
                    st.success("👏 Good Job!")

                elif percentage >= 50:
                    st.warning("🙂 Keep Practicing!")

                else:
                    st.error("📚 Needs More Practice!")

                st.divider()

                st.subheader("📖 Correct Answers")

                for i, q in enumerate(quiz):

                    user = user_answers[i]
                    correct = q["answer"]

                    if user == correct:

                        st.success(
                            f"Q{i+1}: Correct ✅ ({correct})"
                        )

                    else:

                        st.error(
                            f"Q{i+1}: Your Answer: {user} ❌ | Correct: {correct} ✅"
                        )

                        st.write(
                            f"✔ Correct Option: {q['options'][correct]}"
                        )