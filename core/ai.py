import os
def ask_gemini(prompt):
    key=os.getenv("GEMINI_API_KEY")
    if not key: return None
    try:
        from google import genai
        client=genai.Client(api_key=key)
        response=client.models.generate_content(model=os.getenv("GEMINI_MODEL","gemini-3.5-flash-lite"),contents=prompt)
        return response.text.strip() if response and response.text else None
    except Exception:
        return None
