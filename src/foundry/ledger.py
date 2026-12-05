"""Minimal append-only SQLite ledger for evidence and routing decisions."""

from dataclasses import dataclass
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3
from typing import Mapping


@dataclass(frozen=True)
class LedgerRecord:
    sequence: int
    record_id: str
    record_type: str
    payload: Mapping[str, object]
    appended_at: str


class Ledger:
    def __init__(self, path: str | Path) -> None:
        self.connection = sqlite3.connect(path)
        self.connection.execute(
            """CREATE TABLE IF NOT EXISTS ledger_entries (
            sequence INTEGER PRIMARY KEY AUTOINCREMENT,
            record_id TEXT NOT NULL UNIQUE,
            record_type TEXT NOT NULL,
            payload_json TEXT NOT NULL,
            appended_at TEXT NOT NULL)"""
        )
        self.connection.commit()

    def append(self, record_id: str, record_type: str, payload: Mapping[str, object]) -> LedgerRecord:
        appended_at = datetime.now(timezone.utc).isoformat()
        serialized = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        with self.connection:
            cursor = self.connection.execute(
                "INSERT INTO ledger_entries (record_id, record_type, payload_json, appended_at) VALUES (?, ?, ?, ?)",
                (record_id, record_type, serialized, appended_at),
            )
        return LedgerRecord(cursor.lastrowid, record_id, record_type, json.loads(serialized), appended_at)

    def entries(self) -> list[LedgerRecord]:
        rows = self.connection.execute(
            "SELECT sequence, record_id, record_type, payload_json, appended_at FROM ledger_entries ORDER BY sequence"
        )
        return [LedgerRecord(row[0], row[1], row[2], json.loads(row[3]), row[4]) for row in rows]

    def close(self) -> None:
        self.connection.close()
