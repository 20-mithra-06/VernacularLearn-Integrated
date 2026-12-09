import streamlit as st

from core.ai import ask_gemini
from core.db import log_activity


def render_assistant():
    st.title("AI Learning Assistant")
    st.write("Ask questions and get simple explanations for your studies.")
    st.caption("Powered by Google Gemini AI")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    if st.button("Clear Conversation", key="clear_ai_chat"):
        st.session_state.chat = []
        st.rerun()

    for message in st.session_state.chat:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Ask me anything about your studies...")

    if prompt and prompt.strip():
        prompt = prompt.strip()

        st.session_state.chat.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Preparing your answer..."):
                answer = ask_gemini(
                    "Explain in simple student-friendly language. "
                    "Use examples and numbered steps where useful. "
                    "Be accurate. Question: " + prompt
                )

            if not answer:
                answer = (
                    "**AI service is unavailable.**\n\n"
                    "Please configure GEMINI_API_KEY to enable live AI answers."
                )

            st.markdown(answer)

        st.session_state.chat.append({
            "role": "assistant",
            "content": answer
        })

        user = st.session_state.get("user")

        if user and user.get("email"):
            try:
                log_activity(
                    user["email"],
                    "Asked AI Assistant",
                    prompt[:100]
                )
            except Exception:
                pass

        st.rerun()
