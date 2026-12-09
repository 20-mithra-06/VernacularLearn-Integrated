# Render Deployment Guide

1. Push the integrated VernacularLearn project to a GitHub repository.
2. In Render, choose **New → Blueprint** and connect the repository (or create a Python web service manually).
3. Use `pip install -r requirements.txt` as the build command.
4. Use `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true` as the start command.
5. Add `GEMINI_API_KEY` under the service's Environment settings. Mark it secret; never commit the value. Optionally set `GEMINI_MODEL=gemini-2.5-flash`.
6. If the service supports persistent disks, attach one mounted at `/var/data` and set `VERNACULARLEARN_DB_PATH=/var/data/vernacularlearn.db`. Ensure the disk plan is eligible before relying on persistence.
7. Deploy and inspect the Render logs for startup errors.

The included `render.yaml` declares the service and database path. A path alone does not create a persistent disk; configure the disk in Render for your plan. Without a persistent disk, SQLite records may be lost when the instance is replaced. This project has not been deployed as part of this package build.
