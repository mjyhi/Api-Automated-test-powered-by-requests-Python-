"""数据库工具（目前支持 SQLite）。"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from typing import Any, Iterable, List, Optional
from urllib.parse import urlparse


@dataclass
class DBConfig:
    db_url: str


class DBClient:
    def __init__(self, config: DBConfig):
        self.config = config
        self._conn: Optional[sqlite3.Connection] = None

    def _sqlite_path(self) -> str:
        parsed = urlparse(self.config.db_url)
        # sqlite:///absolute/path or sqlite:////absolute/path
        if parsed.scheme not in {"sqlite", "sqlite+aiosqlite"}:
            raise ValueError(f"Unsupported DB scheme: {parsed.scheme}")
        path = parsed.path
        if not path:
            raise ValueError("SQLite path is empty")
        return path

    def connect(self) -> None:
        path = self._sqlite_path()
        self._conn = sqlite3.connect(path)
        self._conn.row_factory = sqlite3.Row

    def close(self) -> None:
        if self._conn:
            self._conn.close()
            self._conn = None

    def execute(self, sql: str, params: Optional[Iterable[Any]] = None) -> int:
        self._ensure_conn()
        cur = self._conn.cursor()
        cur.execute(sql, tuple(params or []))
        self._conn.commit()
        return cur.rowcount

    def query_one(self, sql: str, params: Optional[Iterable[Any]] = None) -> Optional[sqlite3.Row]:
        self._ensure_conn()
        cur = self._conn.cursor()
        cur.execute(sql, tuple(params or []))
        return cur.fetchone()

    def query_all(self, sql: str, params: Optional[Iterable[Any]] = None) -> List[sqlite3.Row]:
        self._ensure_conn()
        cur = self._conn.cursor()
        cur.execute(sql, tuple(params or []))
        return cur.fetchall()

    def _ensure_conn(self) -> None:
        if not self._conn:
            self.connect()
