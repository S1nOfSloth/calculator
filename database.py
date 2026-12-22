import os
import sqlite3
from contextlib import closing


def connect():
    db = sqlite3.connect(os.environ.get("DB_PATH", "history.db"))
    db.execute("CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY, record TEXT)")
    return db


def add(record):
    with closing(connect()) as db, db:
        db.execute("INSERT INTO history (record) VALUES (?)", (record,))


def latest(limit=10):
    with closing(connect()) as db:
        rows = db.execute("SELECT record FROM history ORDER BY id DESC LIMIT ?", (limit,))
        return [row[0] for row in rows]


def clear():
    with closing(connect()) as db, db:
        db.execute("DELETE FROM history")
