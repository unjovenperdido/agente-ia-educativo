"""Persistencia en SQLite: un solo archivo, sobrevive a reinicios y apagones."""
from __future__ import annotations

import sqlite3
import time
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS repos(
    full_name TEXT PRIMARY KEY, topic TEXT, stars INTEGER, pushed_at TEXT, license TEXT,
    size_kb INTEGER, description TEXT, score REAL, quality REAL,
    status TEXT DEFAULT 'pending',      -- pending | working | done | failed
    added_ts REAL, done_ts REAL);
CREATE TABLE IF NOT EXISTS experiments(
    id INTEGER PRIMARY KEY AUTOINCREMENT, cycle INTEGER, repo TEXT, strategy TEXT, command TEXT,
    returncode INTEGER, timed_out INTEGER, duration REAL, outcome TEXT,  -- ok | fail | timeout
    stdout TEXT, stderr TEXT, ts REAL);
CREATE TABLE IF NOT EXISTS lessons(
    id INTEGER PRIMARY KEY AUTOINCREMENT, cycle INTEGER, repo TEXT, category TEXT, text TEXT, ts REAL);
CREATE TABLE IF NOT EXISTS kv(key TEXT PRIMARY KEY, value TEXT);
CREATE INDEX IF NOT EXISTS idx_repos_status_score ON repos(status, score DESC);
"""


class DB:
    def __init__(self, path: Path):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.executescript(SCHEMA)

    # ---- estado clave-valor ----
    def kv_get(self, key: str, default=None):
        row = self.conn.execute("SELECT value FROM kv WHERE key=?", (key,)).fetchone()
        return row["value"] if row else default

    def kv_set(self, key: str, value) -> None:
        with self.conn:
            self.conn.execute("INSERT OR REPLACE INTO kv VALUES(?,?)", (key, str(value)))

    # ---- cola de repos ----
    def recover(self) -> int:
        """Si el proceso murió a mitad de un repo, vuelve a ponerlo en cola."""
        with self.conn:
            cur = self.conn.execute("UPDATE repos SET status='pending' WHERE status='working'")
        return cur.rowcount

    def add_repo(self, r: dict, score: float) -> bool:
        with self.conn:
            cur = self.conn.execute(
                "INSERT OR IGNORE INTO repos(full_name,topic,stars,pushed_at,license,size_kb,description,score,added_ts)"
                " VALUES(?,?,?,?,?,?,?,?,?)",
                (r["full_name"], r["topic"], r["stars"], r["pushed_at"], r["license"],
                 r["size_kb"], r["description"], score, time.time()))
        return cur.rowcount > 0

    def pending_count(self) -> int:
        return self.conn.execute("SELECT COUNT(*) c FROM repos WHERE status='pending'").fetchone()["c"]

    def done_count(self) -> int:
        return self.conn.execute("SELECT COUNT(*) c FROM repos WHERE status='done'").fetchone()["c"]

    def next_pending(self):
        return self.conn.execute(
            "SELECT * FROM repos WHERE status='pending' ORDER BY score DESC LIMIT 1").fetchone()

    def set_status(self, name: str, status: str, quality: float | None = None) -> None:
        with self.conn:
            self.conn.execute(
                "UPDATE repos SET status=?, quality=COALESCE(?,quality), done_ts=? WHERE full_name=?",
                (status, quality, time.time() if status in ("done", "failed") else None, name))

    # ---- experimentos y lecciones ----
    def log_experiment(self, cycle, repo, strategy, command, res, outcome) -> None:
        with self.conn:
            self.conn.execute(
                "INSERT INTO experiments(cycle,repo,strategy,command,returncode,timed_out,duration,outcome,stdout,stderr,ts)"
                " VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                (cycle, repo, strategy, command, res.returncode, int(res.timed_out), res.duration,
                 outcome, res.stdout[-2000:], res.stderr[-2000:], time.time()))

    def add_lesson(self, cycle, repo, category, text) -> None:
        with self.conn:
            self.conn.execute("INSERT INTO lessons(cycle,repo,category,text,ts) VALUES(?,?,?,?,?)",
                              (cycle, repo, category, text, time.time()))

    def strategy_stats(self) -> dict[str, tuple[int, int]]:
        rows = self.conn.execute(
            "SELECT strategy, SUM(outcome='ok') ok, COUNT(*) n FROM experiments GROUP BY strategy").fetchall()
        return {r["strategy"]: (r["ok"] or 0, r["n"]) for r in rows}

    def lesson_counts(self) -> list[tuple[str, int]]:
        rows = self.conn.execute(
            "SELECT category, COUNT(*) n FROM lessons GROUP BY category ORDER BY n DESC").fetchall()
        return [(r["category"], r["n"]) for r in rows]

    def lessons_for(self, repo: str, cycle: int):
        return self.conn.execute(
            "SELECT category,text FROM lessons WHERE repo=? AND cycle=?", (repo, cycle)).fetchall()
