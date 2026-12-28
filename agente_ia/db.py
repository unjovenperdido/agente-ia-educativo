"""Persistencia en SQLite: un solo archivo, sobrevive a reinicios y apagones."""
from __future__ import annotations

import json
import sqlite3
import time
from pathlib import Path

from config import STRENGTH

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
CREATE TABLE IF NOT EXISTS topics(
    name TEXT PRIMARY KEY, pulls INTEGER DEFAULT 0, reward REAL DEFAULT 0,
    origin TEXT, added_ts REAL);              -- origin: semilla | curiosidad
CREATE TABLE IF NOT EXISTS traces(            -- trayectorias de decisión (idea de OpenJarvis: aprender de trazas locales)
    id INTEGER PRIMARY KEY AUTOINCREMENT, cycle INTEGER, repo TEXT, kind TEXT, data TEXT, ts REAL);
CREATE TABLE IF NOT EXISTS skills(            -- habilidades aprendidas y reutilizables
    name TEXT PRIMARY KEY, kind TEXT, arg TEXT, wins INTEGER DEFAULT 0, uses INTEGER DEFAULT 0,
    promoted INTEGER DEFAULT 0, created_ts REAL);
CREATE TABLE IF NOT EXISTS metrics(           -- eficiencia por ciclo (idea de OpenJarvis: coste como métrica de primer nivel)
    cycle INTEGER PRIMARY KEY, seconds REAL, sandbox_seconds REAL, disk_mb REAL,
    repos_done INTEGER, api_calls INTEGER);
CREATE TABLE IF NOT EXISTS memoria_meta(      -- uso de cada recuerdo (clave = rowid de memory_fts): base del olvido
    rid INTEGER PRIMARY KEY, creado REAL, ultimo_uso REAL, usos INTEGER DEFAULT 0, fijado INTEGER DEFAULT 0);
CREATE INDEX IF NOT EXISTS idx_repos_status_score ON repos(status, score DESC);
"""


class DB:
    def __init__(self, path: Path):
        self.conn = sqlite3.connect(path)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        self.conn.executescript(SCHEMA)
        try:  # Memoria con búsqueda de texto completo (SQLite FTS5, gratis y local)
            self.conn.execute("CREATE VIRTUAL TABLE IF NOT EXISTS memory_fts USING fts5(kind, ref, text)")
            self.has_fts = True
        except sqlite3.OperationalError:
            self.has_fts = False

    def close(self) -> None:
        try:
            self.conn.close()
        except sqlite3.Error:
            pass

    def __del__(self) -> None:
        self.close()

    # ---- memoria indexada ----
    def index(self, kind: str, ref: str, text: str) -> None:
        if self.has_fts and text.strip():
            with self.conn:
                cur = self.conn.execute("INSERT INTO memory_fts(kind,ref,text) VALUES(?,?,?)", (kind, ref, text[:4000]))
                self.conn.execute("INSERT OR IGNORE INTO memoria_meta(rid,creado,usos) VALUES(?,?,0)", (cur.lastrowid, time.time()))

    def tocar(self, rids: list[int]) -> None:
        """Marca recuerdos como usados (alimenta el olvido: lo que se consulta se conserva)."""
        if rids:
            with self.conn:
                self.conn.executemany("UPDATE memoria_meta SET usos=usos+1, ultimo_uso=? WHERE rid=?",
                                      [(time.time(), r) for r in rids])

    # ---- temas ----
    def add_topic(self, name: str, origin: str) -> bool:
        with self.conn:
            cur = self.conn.execute("INSERT OR IGNORE INTO topics(name,origin,added_ts) VALUES(?,?,?)",
                                    (name, origin, time.time()))
        return cur.rowcount > 0

    def topic_rows(self):
        return self.conn.execute("SELECT * FROM topics ORDER BY added_ts, name").fetchall()

    def topic_count(self) -> int:
        return self.conn.execute("SELECT COUNT(*) c FROM topics").fetchone()["c"]

    def bump_topic(self, name: str, pulls: int = 0, reward: float = 0.0) -> None:
        with self.conn:
            self.conn.execute("UPDATE topics SET pulls=pulls+?, reward=reward+? WHERE name=?", (pulls, reward, name))

    # ---- trazas y habilidades ----
    def log_trace(self, cycle: int, repo: str, kind: str, data: dict) -> None:
        with self.conn:
            self.conn.execute("INSERT INTO traces(cycle,repo,kind,data,ts) VALUES(?,?,?,?,?)",
                              (cycle, repo, kind, json.dumps(data, ensure_ascii=False)[:2000], time.time()))

    def skill_win(self, name: str, kind: str, arg: str, promote_at: int = 2) -> bool:
        """Registra un éxito. Devuelve True si la habilidad acaba de ser promovida."""
        with self.conn:
            self.conn.execute("INSERT OR IGNORE INTO skills(name,kind,arg,created_ts) VALUES(?,?,?,?)",
                              (name, kind, arg, time.time()))
            self.conn.execute("UPDATE skills SET wins=wins+1, uses=uses+1 WHERE name=?", (name,))
            row = self.conn.execute("SELECT wins, promoted FROM skills WHERE name=?", (name,)).fetchone()
            if row["wins"] >= promote_at and not row["promoted"]:
                self.conn.execute("UPDATE skills SET promoted=1 WHERE name=?", (name,))
                return True
        return False

    def skill_use(self, name: str, success: bool, min_uses: int = 5, min_rate: float = 0.5) -> bool:
        """Registra un uso. Devuelve True si la habilidad se acaba de retirar por rendir poco."""
        with self.conn:
            self.conn.execute("UPDATE skills SET uses=uses+1, wins=wins+? WHERE name=?", (int(success), name))
            row = self.conn.execute("SELECT wins, uses, promoted FROM skills WHERE name=?", (name,)).fetchone()
            if row and row["promoted"] == 1 and row["uses"] >= min_uses and row["wins"] / row["uses"] < min_rate:
                self.conn.execute("UPDATE skills SET promoted=-1 WHERE name=?", (name,))  # -1 = retirada
                return True
        return False

    def promoted_skills(self, kind: str):
        return self.conn.execute("SELECT * FROM skills WHERE promoted=1 AND kind=?", (kind,)).fetchall()

    def skill_rows(self):
        return self.conn.execute("SELECT * FROM skills ORDER BY wins DESC").fetchall()

    # ---- métricas ----
    def log_metrics(self, cycle, seconds, sandbox_seconds, disk_mb, repos_done, api_calls) -> None:
        with self.conn:
            self.conn.execute("INSERT OR REPLACE INTO metrics VALUES(?,?,?,?,?,?)",
                              (cycle, seconds, sandbox_seconds, disk_mb, repos_done, api_calls))

    def cycle_sandbox_seconds(self, cycle: int) -> float:
        return self.conn.execute("SELECT COALESCE(SUM(duration),0) s FROM experiments WHERE cycle=?",
                                 (cycle,)).fetchone()["s"]

    def strong_success_rate(self, window: int = 30):
        """Tasa de éxito reciente de las pruebas 'fuertes'. None si aún hay pocos datos."""
        rows = self.conn.execute("SELECT strategy, outcome FROM experiments WHERE outcome != 'sin_pruebas' ORDER BY id DESC LIMIT 300").fetchall()
        strong = [r for r in rows if STRENGTH.get(r["strategy"].split("+")[0], 0) >= 0.7
                  and "+llm" not in r["strategy"]][:window]
        if len(strong) < 5:
            return None
        return sum(r["outcome"] == "ok" for r in strong) / len(strong)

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
        self.index("leccion", repo, f"{category}: {text}")  # toda lección queda disponible para recordarla

    def strategy_stats(self) -> dict[str, tuple[int, int]]:
        rows = self.conn.execute(
            "SELECT strategy, SUM(outcome='ok') ok, COUNT(*) n FROM experiments "
            "WHERE outcome != 'sin_pruebas' GROUP BY strategy").fetchall()   # 'sin pruebas' no enseña nada sobre la estrategia
        return {r["strategy"]: (r["ok"] or 0, r["n"]) for r in rows}

    def lesson_counts(self) -> list[tuple[str, int]]:
        rows = self.conn.execute(
            "SELECT category, COUNT(*) n FROM lessons GROUP BY category ORDER BY n DESC").fetchall()
        return [(r["category"], r["n"]) for r in rows]

    def lessons_for(self, repo: str, cycle: int):
        return self.conn.execute(
            "SELECT category,text FROM lessons WHERE repo=? AND cycle=?", (repo, cycle)).fetchall()
