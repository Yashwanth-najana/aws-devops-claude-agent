
import sqlite3
import os
from datetime import datetime

DB_PATH = "data/sessions.db"


def initialize_database():
    os.makedirs("data", exist_ok=True)

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                session_id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                FOREIGN KEY(session_id) REFERENCES sessions(session_id)
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS session_usage (
                session_id TEXT PRIMARY KEY,
                input_tokens INTEGER DEFAULT 0,
                output_tokens INTEGER DEFAULT 0,
                FOREIGN KEY(session_id) REFERENCES sessions(session_id)
            )
        """)


def create_session(session_id, user_id):
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            INSERT OR IGNORE INTO sessions
            (session_id, user_id, created_at)
            VALUES (?, ?, ?)
        """, (session_id, user_id, datetime.now().isoformat()))

        connection.execute("""
            INSERT OR IGNORE INTO session_usage
            (session_id, input_tokens, output_tokens)
            VALUES (?, 0, 0)
        """, (session_id,))


def load_history(session_id, user_id):
    with sqlite3.connect(DB_PATH) as connection:
        session = connection.execute(
            "SELECT user_id FROM sessions WHERE session_id = ?",
            (session_id,)
        ).fetchone()

        if session is None:
            return None

        if session[0] != user_id:
            raise PermissionError("This session belongs to another user.")

        rows = connection.execute("""
            SELECT role, content
            FROM messages
            WHERE session_id = ?
            ORDER BY id
        """, (session_id,)).fetchall()

    return [
        {"role": role, "content": content}
        for role, content in rows
    ]


def save_history(session_id, user_id, history):
    create_session(session_id, user_id)

    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            "DELETE FROM messages WHERE session_id = ?",
            (session_id,)
        )

        for message in history:
            content = message["content"]

            connection.execute("""
                INSERT INTO messages (session_id, role, content)
                VALUES (?, ?, ?)
            """, (session_id, message["role"], content))


def get_session_usage(session_id):
    with sqlite3.connect(DB_PATH) as connection:
        row = connection.execute("""
            SELECT input_tokens, output_tokens
            FROM session_usage
            WHERE session_id = ?
        """, (session_id,)).fetchone()

    if row is None:
        return 0, 0

    return row[0], row[1]


def update_session_usage(session_id, input_tokens, output_tokens):
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            INSERT OR IGNORE INTO session_usage
            (session_id, input_tokens, output_tokens)
            VALUES (?, 0, 0)
        """, (session_id,))

        connection.execute("""
            UPDATE session_usage
            SET input_tokens = input_tokens + ?,
                output_tokens = output_tokens + ?
            WHERE session_id = ?
        """, (input_tokens, output_tokens, session_id))