import os
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

_default_db = Path(__file__).resolve().parent.parent / "vernacularlearn.db"
DB_PATH = Path(os.getenv("VERNACULARLEARN_DB_PATH", str(_default_db)))
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

def connect():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False, timeout=20)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    with connect() as c:
        c.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL, created_at TEXT NOT NULL)")
        c.execute("CREATE TABLE IF NOT EXISTS quiz_attempts(id INTEGER PRIMARY KEY, email TEXT NOT NULL, topic TEXT NOT NULL, score INTEGER NOT NULL, total INTEGER NOT NULL, created_at TEXT NOT NULL)")
        c.execute("CREATE TABLE IF NOT EXISTS activity(id INTEGER PRIMARY KEY, email TEXT NOT NULL, action TEXT NOT NULL, detail TEXT, created_at TEXT NOT NULL)")

def log_activity(email, action, detail=""):
    with connect() as c:
        c.execute("INSERT INTO activity(email,action,detail,created_at) VALUES(?,?,?,?)", (email, action, detail, datetime.now(timezone.utc).isoformat()))

def get_user_stats(email):
    with connect() as c:
        row = c.execute("SELECT COUNT(*) n, COALESCE(AVG(100.0*score/NULLIF(total,0)),0) avg FROM quiz_attempts WHERE email=?", (email,)).fetchone()
    return {"quizzes": row["n"], "average": round(row["avg"], 1)}

def get_recent_activity(email, limit=6):
    with connect() as c:
        return c.execute("SELECT action,detail,created_at FROM activity WHERE email=? ORDER BY id DESC LIMIT ?", (email, limit)).fetchall()

def save_attempt(email, topic, score, total):
    with connect() as c:
        c.execute("INSERT INTO quiz_attempts(email,topic,score,total,created_at) VALUES(?,?,?,?,?)", (email, topic, score, total, datetime.now(timezone.utc).isoformat()))
    log_activity(email, "Completed quiz", f"{topic}: {score}/{total}")
