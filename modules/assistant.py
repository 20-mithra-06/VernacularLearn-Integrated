import streamlit as st
from core.ai import ask_gemini
from core.db import log_activity

def render_assistant():
    st.title("🤖 AI Learning Assistant")
    st.write("Ask questions, request simple explanations, or create a quick summary.")
    if "chat" not in st.session_state: st.session_state.chat=[]
    for msg in st.session_state.chat:
        with st.chat_message(msg["role"]): st.markdown(msg["content"])
    prompt=st.chat_input("Ask me anything about your studies...")
    if prompt:
        st.session_state.chat.append({"role":"user","content":prompt})
        answer=ask_gemini("Explain in simple student-friendly language. Be accurate and structured. Question: "+prompt)
        if not answer:
            answer=("**Demo assistant response**\n\nHere is a simple way to approach your question:\n\n"
                    "1. Identify the main concept.\n2. Break it into smaller steps.\n3. Work through one example.\n4. Review the key points.\n\n"
                    "Live AI is unavailable. Configure `GEMINI_API_KEY` to enable Gemini-generated answers.")
        st.session_state.chat.append({"role":"assistant","content":answer})
        if st.session_state.get("user"): log_activity(st.session_state.user["email"],"Asked AI Assistant",prompt[:100])
        st.rerun()
    if st.button("Clear conversation"):
        st.session_state.chat=[]; st.rerun()
