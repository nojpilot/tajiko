from __future__ import annotations

import aiosqlite
from urllib.parse import urlparse
from pathlib import Path


class Database:
    def __init__(self, database_url: str):
        self.database_url = database_url
        self.path = self._sqlite_path(database_url)

    @staticmethod
    def _sqlite_path(database_url: str) -> str:
        parsed = urlparse(database_url)
        if parsed.scheme and parsed.scheme != "sqlite":
            raise ValueError("Only sqlite is supported in the local skeleton")
        raw_path = parsed.path or "./tajiko.db"
        path = raw_path.lstrip("/")
        if path.startswith("./"):
            return path
        return f"./{path}"

    async def connect(self) -> aiosqlite.Connection:
        conn = await aiosqlite.connect(self.path)
        conn.row_factory = aiosqlite.Row
        return conn

    async def init(self) -> None:
        async with await self.connect() as db:
            await db.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tg_id INTEGER UNIQUE NOT NULL,
                    username TEXT,
                    level TEXT DEFAULT 'A0',
                    timezone TEXT DEFAULT 'Asia/Dushanbe',
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                );

                CREATE TABLE IF NOT EXISTS progress (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    lesson_id TEXT NOT NULL,
                    status TEXT DEFAULT 'in_progress',
                    score REAL DEFAULT 0,
                    updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(user_id, lesson_id)
                );

                CREATE TABLE IF NOT EXISTS srs_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    item_id TEXT NOT NULL,
                    ef REAL DEFAULT 2.5,
                    interval INTEGER DEFAULT 1,
                    reps INTEGER DEFAULT 0,
                    due_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(user_id, item_id)
                );

                CREATE TABLE IF NOT EXISTS streaks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER UNIQUE NOT NULL,
                    current INTEGER DEFAULT 0,
                    best INTEGER DEFAULT 0,
                    last_active TEXT
                );

                CREATE TABLE IF NOT EXISTS events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    type TEXT NOT NULL,
                    payload TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                );
                """
            )
            await db.commit()


async def ensure_db_path_exists(database_url: str) -> None:
    parsed = urlparse(database_url)
    if parsed.scheme and parsed.scheme != "sqlite":
        return
    raw_path = parsed.path or "./tajiko.db"
    path = raw_path.lstrip("/")
    Path(path).parent.mkdir(parents=True, exist_ok=True)
