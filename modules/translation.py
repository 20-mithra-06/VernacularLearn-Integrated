import streamlit as st
from core.db import log_activity
from core.ai import ask_gemini

LANGUAGES = [
    "English", "Telugu", "Hindi", "Tamil", "Kannada",
    "Malayalam", "Bengali", "Marathi", "Urdu",
    "French", "Spanish"
]


def render_translation():
    st.title("🌐 Translation Studio")
    st.write("Convert text into a language that feels familiar.")

    # Initialize session state
    if "translation_result" not in st.session_state:
        st.session_state.translation_result = ""

    if "translation_text" not in st.session_state:
        st.session_state.translation_text = ""

    if "translation_source" not in st.session_state:
        st.session_state.translation_source = "English"

    if "translation_target" not in st.session_state:
        st.session_state.translation_target = "Telugu"

    # Language selection
    c1, c2 = st.columns(2)

    with c1:
        source = st.selectbox(
            "From",
            LANGUAGES,
            key="translation_source"
        )

    with c2:
        target = st.selectbox(
            "Translate to",
            LANGUAGES,
            key="translation_target"
        )

    # Swap languages
    if st.button("⇄ Swap Languages"):
        st.session_state.translation_source = target
        st.session_state.translation_target = source
        st.rerun()

    # Input text
    source_text = st.text_area(
        "Your text",
        height=170,
        placeholder="Type or paste text here...",
        key="translation_text"
    )

    st.caption(f"Characters: {len(source_text)}")

    if st.button("✨ Translate", use_container_width=True):

        if not source_text.strip():
            st.warning("Please enter text to translate.")

        elif source == target:
            st.info("Choose two different languages.")

        else:
            prompt = (
                f"Translate the following text from {source} "
                f"to {target}. Return only the translation, "
                f"preserving the original meaning:\n{source_text}"
            )

            try:
                with st.spinner("Translating your text..."):
                    result = ask_gemini(prompt)

                if result and str(result).strip():
                    st.session_state.translation_result = str(result).strip()

                    if st.session_state.get("user"):
                        log_activity(
                            st.session_state.user["email"],
                            "Translated text",
                            f"{source} → {target}"
                        )
                else:
                    st.session_state.translation_result = ""
                    st.error(
                        "Translation failed. Please check your "
                        "Gemini API configuration and try again."
                    )

            except Exception as e:
                st.session_state.translation_result = ""
                st.error(f"Translation error: {e}")

    # Display result
    result = st.session_state.translation_result

    if result:
        st.markdown("### Translation Result")
        st.text_area(
            "Output",
            value=result,
            height=170,
            disabled=True
        )

        if st.button("🗑️ Clear Result"):
            st.session_state.translation_result = ""
            st.rerun()

    if st.button("Clear All"):
        st.session_state.translation_result = ""
        st.session_state.translation_text = ""
        st.rerun()
