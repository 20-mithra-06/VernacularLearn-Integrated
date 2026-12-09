import hashlib, hmac, os, re
from datetime import datetime, timezone
from .db import connect, log_activity

def _hash(password, salt=None):
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 260000)
    return salt.hex() + "$" + digest.hex()

def _verify(password, stored):
    try:
        salt_hex, digest_hex = stored.split("$",1)
        return hmac.compare_digest(_hash(password, bytes.fromhex(salt_hex)).split("$",1)[1], digest_hex)
    except Exception: return False

def signup(name, email, password):
    name, email = name.strip(), email.strip().lower()
    if len(name) < 2: return False, "Enter a valid name."
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email): return False, "Enter a valid email."
    if len(password) < 8: return False, "Password must contain at least 8 characters."
    try:
        with connect() as c:
            c.execute("INSERT INTO users(name,email,password_hash,created_at) VALUES(?,?,?,?)",
                      (name,email,_hash(password),datetime.now(timezone.utc).isoformat()))
        log_activity(email,"Created account","Welcome to VernacularLearn")
        return True, "Account created. You can now log in."
    except Exception: return False, "An account with this email may already exist."

def login(email, password):
    email=email.strip().lower()
    with connect() as c: row=c.execute("SELECT name,email,password_hash FROM users WHERE email=?",(email,)).fetchone()
    if row and _verify(password,row["password_hash"]):
        log_activity(email,"Logged in","")
        return {"name":row["name"],"email":row["email"]}
    return None
