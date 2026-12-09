import os
import logging

logger = logging.getLogger(__name__)


def ask_gemini(prompt):
    if not isinstance(prompt, str) or not prompt.strip():
        return None

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        logger.warning("Gemini API key is missing.")
        return None

    model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    try:
        from google import genai

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=model,
            contents=prompt.strip()
        )

        if response and response.text:
            return response.text.strip()

        logger.warning("Gemini returned an empty response.")
        return None

    except Exception:
        logger.exception("Gemini API request failed.")
        return None
