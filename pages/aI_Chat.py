import streamlit as st
from chatbot.gemini import ask_ai
from database.analytics import increment_chat
from theme import load_theme

st.set_page_config(
    page_title="AI Study Chat",
    page_icon="🤖",
    layout="wide"
)

load_theme()

# -----------------------------
# Check Login
# -----------------------------
if "logged_in" not in st.session_state:
    st.warning("Please login first.")
    st.stop()

# -----------------------------
# Initialize Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("🎓 AI Study Companion")
    
    st.write(f"👋 Welcome, {st.session_state['name']}")

    st.divider()

    if st.button("🏠 Home", use_container_width=True):
        st.switch_page("pages/Dashboard.py")

    if st.button("🗑 Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# -----------------------------
# Main Page
# -----------------------------
st.title("🤖 AI Study Assistant")

st.info("💡 Ask any academic question and receive AI-powered explanations in simple language.")

st.divider()

if len(st.session_state.messages) == 0:
    st.info("👋 Start your conversation by asking your first study question.")
# Display Chat History
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# Chat Input
# -----------------------------
prompt = st.chat_input("💬 Type your question here...")

if prompt:

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("🤖 AI is generating your answer..."):

            answer = ask_ai(prompt)

            # Increase AI Chat counter in Database
            increment_chat(st.session_state["user_id"])

        st.markdown(answer)

    # Save AI response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # Refresh page
    st.rerun()