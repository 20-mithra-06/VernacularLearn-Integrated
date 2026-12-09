# VernacularLearn — Learning Without Language Barriers

A modular EdTech application built with **Python, Streamlit, SQLite and Google Gemini**. This redesign uses a premium dark navy / deep blue / electric blue interface and a horizontal top navigation bar.

## Features

- Responsive Streamlit interface with horizontal navigation (Home, Dashboard, Translate, AI Assistant, Practice, Profile, Login / Sign Up)
- User registration and login with salted PBKDF2-HMAC-SHA256 password hashing
- SQLite persistence for users, quiz attempts and learning activity
- Translation Studio with language selection and Gemini-powered translation when configured
- AI Learning Assistant with session chat history and Gemini integration
- Topic-wise MCQ practice, answer explanations, score calculation and saved attempts
- Personal dashboard and profile learning snapshot
- Demo fallbacks when Gemini is not configured (clearly identified as demo output)

## Technology (preserved)

- Python 3.10+
- Streamlit
- SQLite
- `google-genai` Gemini SDK
- `python-dotenv` for local `.env` loading

No Supabase, Node.js, Express, React or Power BI has been introduced.

## Run locally — Windows PowerShell

```powershell
cd path\to\VernacularLearn
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env`, replace the placeholder with your Gemini API key, then run:

```powershell
streamlit run app.py
```

The app reads `.env` locally through `python-dotenv`. You can also set `GEMINI_API_KEY` directly in your shell. Never commit `.env` or paste your key into source code.

## Gemini API key

1. Open [Google AI Studio](https://aistudio.google.com/app/apikey) and create an API key.
2. For local development, put it in `.env` as `GEMINI_API_KEY=...`.
3. For Render, open your service's **Environment** settings and add `GEMINI_API_KEY` as a secret environment variable. Add `GEMINI_MODEL` as `gemini-2.5-flash` if desired.
4. Do not add the actual key to GitHub, README files, screenshots or team ZIPs. `.env` is ignored by Git.

Without a key, translation and assistant features use labelled demo fallback responses; these are not live Gemini results.

## Project structure

```text
VernacularLearn/
├── app.py
├── core/
│   ├── auth.py
│   ├── ai.py
│   └── db.py
├── modules/
│   ├── home.py
│   ├── dashboard.py
│   ├── profile.py
│   ├── translation.py
│   ├── assistant.py
│   └── practice.py
├── .streamlit/config.toml
├── .env.example
├── requirements.txt
└── render.yaml
```

## Team ownership / interfaces

All four team ZIPs contain the same runnable integration baseline so every member can launch and test the complete application. `TEAM_SCOPE.md` in each package identifies the files primarily owned by that team.

- **Mithra — Team Leader:** `app.py`, `modules/home.py`, `modules/dashboard.py`, `modules/profile.py`, `core/auth.py`, `core/db.py`, `.streamlit/`
- **Vineeth — Translation:** `modules/translation.py`
- **Hafeez — AI Assistant:** `modules/assistant.py`, `core/ai.py`
- **Pratheek — Practice & Analytics:** `modules/practice.py`, analytics queries in `core/db.py`, dashboard coordination with Mithra

Module entry points are preserved: `render_home()`, `render_dashboard(user)`, `render_translation()`, `render_assistant()`, and `render_practice(user)`. Each module imports shared services from `core` rather than opening a separate database connection implementation.

## GitHub collaboration

1. Create one private GitHub repository for the integrated project.
2. Extract the integrated ZIP and upload the contents of its `VernacularLearn/` folder to the repository root.
3. Add collaborators under **Settings → Collaborators**.
4. Ask each member to work on their assigned files/branch, then open a pull request.
5. Before merging, run the checks below and resolve conflicts in shared files (especially `app.py` and `core/db.py`).
6. Keep `.env`, `*.db`, `.venv/` and `__pycache__/` out of Git.

## Render deployment

The included `render.yaml` defines a Python web service. Connect the GitHub repository to Render and deploy using the Blueprint or configure the service manually:

- Build command: `pip install -r requirements.txt`
- Start command: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true`
- Add `GEMINI_API_KEY` in Render Environment settings (secret); optionally add `GEMINI_MODEL`.

**SQLite persistence warning:** Render's default filesystem can be ephemeral. For persistent SQLite data, attach a persistent disk to an eligible service and set `VERNACULARLEARN_DB_PATH` to a path on that mounted disk, for example `/var/data/vernacularlearn.db`. The database is local-file storage and is not configured for multi-instance production use.

## Validation

```powershell
python -m compileall -q .
python -c "from core.db import init_db; init_db(); from core.auth import signup, login; print('imports and SQLite OK')"
streamlit run app.py
```

The checks above validate Python compilation, imports and SQLite initialization. They do not by themselves constitute browser testing or a completed Render deployment.

## Security and limitations

This is a college project baseline, not a security-audited production identity service. Passwords are salted and hashed, but production deployment should add rate limiting, account recovery, session hardening, monitoring and an appropriate persistent database strategy. Do not store API keys in source control.
