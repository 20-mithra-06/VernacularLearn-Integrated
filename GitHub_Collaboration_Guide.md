# GitHub Collaboration Guide

1. Create a private repository named `VernacularLearn`.
2. Upload the integrated project contents to the repository root.
3. Invite the team from **Settings → Collaborators**.
4. Each member creates a branch and edits only their assigned files (see `TEAM_SCOPE.md` in their team ZIP).
5. Keep shared contracts stable: `app.py` calls each module's `render_*` function; modules reuse shared database and Gemini helpers under `core/`.
6. Open pull requests, review changes, and run `python -m compileall -q .` before merging.
7. Never commit `.env`, Gemini API keys, SQLite database files or virtual environments.

Recommended branch names: `team/mithra-ui`, `feature/vineeth-translation`, `feature/hafeez-assistant`, `feature/pratheek-practice`.
