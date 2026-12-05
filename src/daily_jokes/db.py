import json
import sqlite3
from contextlib import contextmanager
from enum import StrEnum

from daily_jokes.config import DB_PATH, SEED_PATH

class Status(StrEnum):
    ACCEPTED = "accepted"
    DECLINED = "declined"
    REVIEW = "review"

class JokeNotFoundError(Exception):
    pass

class RecipientNotFoundError(Exception):
    pass

class RecipientExistsError(Exception):
    pass


@contextmanager
def get_connection():
    """Opens a short-lived connection; commits on success, rolls back on error."""
    connection = sqlite3.connect(DB_PATH, timeout=10)
    try:
        connection.execute("PRAGMA synchronous=NORMAL")
        connection.row_factory = sqlite3.Row
        with connection:
            yield connection
    finally:
        connection.close()

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    status_values = ", ".join(f"'{status.value}'" for status in Status)
    with get_connection() as connection:
        connection.execute("PRAGMA journal_mode=WAL")
        connection.execute(
            f"""
                CREATE TABLE IF NOT EXISTS jokes
                (id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                source TEXT NOT NULL,
                status TEXT NOT NULL CHECK (status IN ({status_values})),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                reviewed_at TIMESTAMP,
                sent_at TIMESTAMP)
            """
        )

        if connection.execute("SELECT COUNT(*) FROM jokes").fetchone()[0] == 0:
            _seed(connection)


def _seed(connection: sqlite3.Connection):
    with open(SEED_PATH, encoding="utf-8") as file:
        jokes_data = json.load(file)
    connection.executemany(
        "INSERT INTO jokes (text, source, status) VALUES (?, 'positive-example', ?)",
        [(joke, Status.ACCEPTED) for joke in jokes_data["positive-examples"]],
    )


def read_jokes(status: Status) -> list[dict]:
    with get_connection() as connection:
        rows = connection.execute("SELECT id, text FROM jokes WHERE status = ?", (status,)).fetchall()
    return [dict(row) for row in rows]


def count_jokes(status: Status) -> int:
    with get_connection() as connection:
        return connection.execute("SELECT COUNT(*) FROM jokes WHERE status = ?", (status,)).fetchone()[0]


def insert_joke(text: str) -> int:
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO jokes (text, source, status) VALUES (?, 'generated', ?)", (text, Status.REVIEW)
        )
        return cursor.lastrowid
