import sqlite3
import hashlib
import secrets
import re
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "users.db"

def get_connection():
    DB_PATH.parent.mkdir(exist_ok=True)
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

def _hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 200_000).hex()

def signup_user(username, email, password):
    username, email = username.strip(), email.strip().lower()
    if len(username) < 3:
        return False, "Username must contain at least 3 characters."
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return False, "Please enter a valid email address."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    salt = secrets.token_hex(16)
    password_hash = _hash_password(password, salt)
    try:
        with get_connection() as conn:
            conn.execute("INSERT INTO users(username,email,password_hash,salt) VALUES(?,?,?,?)",
                         (username, email, password_hash, salt))
        return True, "Account created successfully. You can now log in."
    except sqlite3.IntegrityError:
        return False, "That username or email is already registered."

def login_user(username, password):
    with get_connection() as conn:
        row = conn.execute("SELECT password_hash,salt FROM users WHERE username=?",
                           (username.strip(),)).fetchone()
    if not row:
        return False, "Invalid username or password."
    return (_hash_password(password, row[1]) == row[0],
            "Login successful." if _hash_password(password, row[1]) == row[0]
            else "Invalid username or password.")
