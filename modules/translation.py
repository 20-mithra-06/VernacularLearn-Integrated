import os, streamlit as st
from core.db import log_activity
from core.ai import ask_gemini

LANGUAGES=["English","Telugu","Hindi","Tamil","Kannada","Malayalam","Bengali","Marathi","Urdu","French","Spanish"]
DEMO={"English":"Hello, how are you?","Telugu":"హలో, మీరు ఎలా ఉన్నారు?","Hindi":"नमस्ते, आप कैसे हैं?","Tamil":"வணக்கம், நீங்கள் எப்படி இருக்கிறீர்கள்?","Kannada":"ನಮಸ್ಕಾರ, ನೀವು ಹೇಗಿದ್ದೀರಿ?","Malayalam":"ഹലോ, സുഖമാണോ?"}
def render_translation():
    st.title("🌐 Translation Studio")
    st.write("Convert text into a language that feels familiar.")
    c1,c2=st.columns(2)
    with c1: source=st.selectbox("From",LANGUAGES,index=0)
    with c2: target=st.selectbox("Translate to",LANGUAGES,index=1)
    source_text=st.text_area("Your text",height=170,placeholder="Type or paste text here...")
    if st.button("✨ Translate",use_container_width=True):
        if not source_text.strip(): st.warning("Please enter text to translate.")
        elif source==target: st.info("Choose two different languages.")
        else:
            prompt=f"Translate the following text from {source} to {target}. Return only the translation, preserving meaning:\n{source_text}"
            result=ask_gemini(prompt)
            if not result:
                result=DEMO.get(target, f"[Demo translation to {target}] {source_text}")
                st.info("Demo mode: add GEMINI_API_KEY to enable live AI translation.")
            st.session_state.translation_result=result
            if st.session_state.get("user"): log_activity(st.session_state.user["email"],"Translated text",f"{source} → {target}")
    result=st.session_state.get("translation_result","")
    if result:
        st.markdown("### Translation result")
        st.text_area("Output",value=result,height=170)
        st.button("Clear result",on_click=lambda:st.session_state.update(translation_result=""))
