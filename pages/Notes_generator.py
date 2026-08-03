import streamlit as st
from notes_generator.pdf_export import create_pdf
from notes_generator.notes import generate_notes
from pdf_module.pdf_reader import extract_text
from database.analytics import increment_notes
from theme import load_theme

st.set_page_config(
    page_title="Notes Generator",
    page_icon="📝",
    layout="wide"
)

load_theme()

# ---------------- Login Check ---------------- #

if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()

# ---------------- Title ---------------- #

st.title("📝 AI Notes Generator")

if st.button("🏠 Home", use_container_width=True):
    st.switch_page("pages/Dashboard.py")

st.divider()

st.write("Generate AI-powered study notes from PDFs or pasted text.")

st.divider()

# ---------------- Input Method ---------------- #

input_method = st.radio(
    "Choose Input Method",
    ["📄 Upload PDF", "✍️ Paste Text"],
    horizontal=True
)

text = ""

# ---------------- Upload PDF ---------------- #

if input_method == "📄 Upload PDF":

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_file:
        text = extract_text(uploaded_file)
        st.success("✅ PDF uploaded successfully!")

# ---------------- Paste Text ---------------- #

else:

    text = st.text_area(
        "Paste your notes here",
        height=250
    )

st.divider()

# ---------------- Note Type ---------------- #

note_type = st.selectbox(
    "Select Note Type",
    [
        "📌 Short Notes",
        "📚 Detailed Notes",
        "📝 Bullet Notes",
        "🎯 Revision Notes",
        "📄 One Page Summary"
    ]
)

note_type_map = {
    "📌 Short Notes": "Short Notes",
    "📚 Detailed Notes": "Detailed Notes",
    "📝 Bullet Notes": "Bullet Notes",
    "🎯 Revision Notes": "Revision Notes",
    "📄 One Page Summary": "One Page Summary"
}

# ---------------- Generate ---------------- #

if st.button("✨ Generate Notes", use_container_width=True):

    if text.strip() == "":
        st.warning("Please upload a PDF or paste some text.")
        st.stop()

    with st.spinner("🤖 Generating Notes..."):

        notes = generate_notes(
            text,
            note_type_map[note_type]
        )
        increment_notes(st.session_state["user_id"])

    pdf = create_pdf(
        "AI Generated Notes",
        notes
    )

    st.success(f"✅ {note_type} generated successfully!")

    # ---------------- Statistics ---------------- #

    word_count = len(notes.split())
    reading_time = max(1, word_count // 200)

    col1, col2 = st.columns(2)

    with col1:
        st.info(f"📖 Word Count: {word_count}")

    with col2:
        st.info(f"⏱ Estimated Reading Time: {reading_time} minute(s)")

    st.divider()

    # ---------------- Notes Display ---------------- #

    st.subheader("📘 Generated Notes")

    st.markdown(
        f"""
<div style="
padding:20px;
border-radius:12px;
background-color:#f8f9fa;
border-left:6px solid #4CAF50;
font-size:17px;
line-height:1.8;
white-space: pre-wrap;
">

{notes}

</div>
""",
        unsafe_allow_html=True
    )

    st.divider()

    # ---------------- Copy Section ---------------- #

    with st.expander("📋 Copy Notes"):
        st.code(notes, language=None)

    st.divider()

    # ---------------- Download ---------------- #

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            "⬇ Download TXT",
            data=notes,
            file_name="AI_Notes.txt",
            mime="text/plain",
            use_container_width=True
        )

    with col2:
        st.download_button(
            "📄 Download PDF",
            data=pdf,
            file_name="AI_Notes.pdf",
            mime="application/pdf",
            use_container_width=True
        )