from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from typing import Iterator

from . import config


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(config.DB_PATH, check_same_thread=False, timeout=15.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute("PRAGMA busy_timeout = 15000;")
    conn.execute("PRAGMA journal_mode = WAL;")
    conn.execute("PRAGMA synchronous = NORMAL;")
    conn.execute("PRAGMA temp_store = MEMORY;")
    return conn


@contextmanager
def db_session() -> Iterator[sqlite3.Connection]:
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def _ensure_column(conn: sqlite3.Connection, table: str, column: str, definition: str) -> None:
    cols = {row["name"] for row in conn.execute(f"PRAGMA table_info({table})").fetchall()}
    if column not in cols:
        conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")


def init_db() -> None:
    with db_session() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                full_name TEXT NOT NULL,
                role TEXT NOT NULL DEFAULT 'student',
                target_level TEXT NOT NULL DEFAULT 'B2 / IELTS 6.5+',
                telegram_handle TEXT DEFAULT '',
                password_hash TEXT NOT NULL,
                xp INTEGER NOT NULL DEFAULT 0,
                streak_days INTEGER NOT NULL DEFAULT 1,
                totp_secret TEXT DEFAULT '',
                totp_enabled INTEGER NOT NULL DEFAULT 0,
                recovery_codes_json TEXT DEFAULT '[]',
                password_changed_at TEXT NOT NULL DEFAULT (datetime('now')),
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS user_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                jti TEXT UNIQUE NOT NULL,
                refresh_token_hash TEXT UNIQUE NOT NULL,
                device_label TEXT NOT NULL DEFAULT 'Web Browser',
                ip_address TEXT NOT NULL DEFAULT '',
                revoked INTEGER NOT NULL DEFAULT 0,
                expires_at INTEGER NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now')),
                last_used_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS security_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                username TEXT NOT NULL DEFAULT '',
                event_type TEXT NOT NULL,
                ip_address TEXT NOT NULL DEFAULT '',
                user_agent TEXT NOT NULL DEFAULT '',
                detail TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS auth_rate_limits (
                rate_key TEXT PRIMARY KEY,
                attempts INTEGER NOT NULL DEFAULT 0,
                locked_until INTEGER NOT NULL DEFAULT 0,
                updated_at INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS telegram_otps (
                code_hash TEXT PRIMARY KEY,
                telegram_handle TEXT NOT NULL,
                full_name TEXT NOT NULL,
                failed_attempts INTEGER NOT NULL DEFAULT 0,
                expires_at INTEGER NOT NULL,
                used INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS courses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                title_uz TEXT NOT NULL,
                title_en TEXT NOT NULL,
                subtitle_uz TEXT NOT NULL,
                subtitle_en TEXT NOT NULL,
                level TEXT NOT NULL,
                badge TEXT NOT NULL DEFAULT 'B2',
                accent_color TEXT NOT NULL DEFAULT 'blue',
                sort_order INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS units (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_id INTEGER NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
                unit_number INTEGER NOT NULL,
                title_uz TEXT NOT NULL,
                title_en TEXT NOT NULL,
                summary_uz TEXT NOT NULL,
                summary_en TEXT NOT NULL,
                grammar_title TEXT NOT NULL,
                grammar_markdown TEXT NOT NULL,
                common_mistake_uz TEXT NOT NULL,
                sort_order INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS vocabulary (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                unit_id INTEGER NOT NULL REFERENCES units(id) ON DELETE CASCADE,
                word TEXT NOT NULL,
                ipa TEXT NOT NULL DEFAULT '',
                part_of_speech TEXT NOT NULL DEFAULT 'noun',
                translation_uz TEXT NOT NULL,
                definition_en TEXT NOT NULL,
                example_en TEXT NOT NULL,
                example_uz TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS mock_exams (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title_uz TEXT NOT NULL,
                title_en TEXT NOT NULL,
                description_uz TEXT NOT NULL,
                description_en TEXT NOT NULL,
                level TEXT NOT NULL,
                duration_minutes INTEGER NOT NULL DEFAULT 15,
                exam_type TEXT NOT NULL DEFAULT 'Mixed',
                is_featured INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                unit_id INTEGER REFERENCES units(id) ON DELETE CASCADE,
                mock_id INTEGER REFERENCES mock_exams(id) ON DELETE CASCADE,
                passage_title TEXT DEFAULT '',
                passage_text TEXT DEFAULT '',
                prompt TEXT NOT NULL,
                options_json TEXT NOT NULL,
                correct_index INTEGER NOT NULL,
                explanation_uz TEXT NOT NULL,
                explanation_en TEXT NOT NULL,
                topic_tag TEXT NOT NULL DEFAULT 'Grammar'
            );

            CREATE TABLE IF NOT EXISTS user_unit_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                unit_id INTEGER NOT NULL REFERENCES units(id) ON DELETE CASCADE,
                completed INTEGER NOT NULL DEFAULT 0,
                quiz_score INTEGER NOT NULL DEFAULT 0,
                quiz_total INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL DEFAULT (datetime('now')),
                UNIQUE(user_id, unit_id)
            );

            CREATE TABLE IF NOT EXISTS user_word_mastery (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                word_id INTEGER NOT NULL REFERENCES vocabulary(id) ON DELETE CASCADE,
                status TEXT NOT NULL DEFAULT 'learning',
                updated_at TEXT NOT NULL DEFAULT (datetime('now')),
                UNIQUE(user_id, word_id)
            );

            CREATE TABLE IF NOT EXISTS exam_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                mock_id INTEGER NOT NULL REFERENCES mock_exams(id) ON DELETE CASCADE,
                score INTEGER NOT NULL,
                total INTEGER NOT NULL,
                percentage REAL NOT NULL,
                estimated_band TEXT NOT NULL,
                duration_seconds INTEGER NOT NULL DEFAULT 0,
                answers_json TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );
            """
        )

        # Safe migrations for pre-existing local SQLite databases
        _ensure_column(conn, "users", "totp_secret", "TEXT DEFAULT ''")
        _ensure_column(conn, "users", "totp_enabled", "INTEGER NOT NULL DEFAULT 0")
        _ensure_column(conn, "users", "recovery_codes_json", "TEXT DEFAULT '[]'")
        _ensure_column(conn, "users", "password_changed_at", "TEXT DEFAULT ''")
        # Rebuild telegram_otps safely if old schema lacked code_hash
        otp_cols = {row["name"] for row in conn.execute("PRAGMA table_info(telegram_otps)").fetchall()}
        if "code_hash" not in otp_cols:
            conn.executescript(
                """
                DROP TABLE IF EXISTS telegram_otps;
                CREATE TABLE telegram_otps (
                    code_hash TEXT PRIMARY KEY,
                    telegram_handle TEXT NOT NULL,
                    full_name TEXT NOT NULL,
                    failed_attempts INTEGER NOT NULL DEFAULT 0,
                    expires_at INTEGER NOT NULL,
                    used INTEGER NOT NULL DEFAULT 0
                );
                """
            )
