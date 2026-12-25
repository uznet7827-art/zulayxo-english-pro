from __future__ import annotations

import hashlib
import json
import os
import secrets
import time
from datetime import datetime, timedelta, timezone
from typing import Any

from ..auth import hash_token_secret
from ..database import _ensure_column, db_session
from .config import get_bot_settings

TASHKENT_TZ = timezone(timedelta(hours=5))

# Shared account the Mini App uses when it is opened without Telegram identity.
# It is not a real learner, so it is kept out of rankings.
GUEST_TG_ID = 99000001


def init_bot_tables() -> None:
    with db_session() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS tg_category_access (
                tg_id INTEGER NOT NULL,
                category_id INTEGER NOT NULL,
                granted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                PRIMARY KEY (tg_id, category_id)
            );

            CREATE TABLE IF NOT EXISTS tg_tts_usage (
                tg_id INTEGER NOT NULL,
                day TEXT NOT NULL,
                used INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (tg_id, day)
            );

            CREATE TABLE IF NOT EXISTS tg_ai_usage (
                tg_id INTEGER NOT NULL,
                day TEXT NOT NULL,
                used INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (tg_id, day)
            );

            CREATE TABLE IF NOT EXISTS bot_meta (
                key TEXT PRIMARY KEY,
                val TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS tg_users (
                tg_id INTEGER PRIMARY KEY,
                username TEXT NOT NULL DEFAULT '',
                first_name TEXT NOT NULL DEFAULT 'Learner',
                referred_by INTEGER,
                referral_count INTEGER NOT NULL DEFAULT 0,
                vip_unlocked INTEGER NOT NULL DEFAULT 1,
                preview_locked INTEGER NOT NULL DEFAULT 0,
                linked_user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
                xp INTEGER NOT NULL DEFAULT 50,
                streak_days INTEGER NOT NULL DEFAULT 1,
                last_active_day TEXT NOT NULL DEFAULT '',
                answered_count INTEGER NOT NULL DEFAULT 0,
                correct_count INTEGER NOT NULL DEFAULT 0,
                joined_at TEXT NOT NULL DEFAULT (datetime('now')),
                last_active_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS tg_referrals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                referrer_id INTEGER NOT NULL REFERENCES tg_users(tg_id) ON DELETE CASCADE,
                referred_id INTEGER UNIQUE NOT NULL REFERENCES tg_users(tg_id) ON DELETE CASCADE,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS bot_categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                sort_order INTEGER NOT NULL DEFAULT 0
            );

            CREATE TABLE IF NOT EXISTS bot_units (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category_id INTEGER NOT NULL REFERENCES bot_categories(id) ON DELETE CASCADE,
                unit_number INTEGER NOT NULL,
                title TEXT NOT NULL,
                is_free INTEGER NOT NULL DEFAULT 1
            );

            CREATE TABLE IF NOT EXISTS bot_questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                unit_id INTEGER NOT NULL REFERENCES bot_units(id) ON DELETE CASCADE,
                prompt TEXT NOT NULL,
                options_json TEXT NOT NULL,
                correct_index INTEGER NOT NULL,
                explanation TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS english_cards (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kind TEXT NOT NULL DEFAULT 'idiom',
                term_en TEXT NOT NULL,
                short_uz TEXT NOT NULL,
                explanation_uz TEXT NOT NULL,
                example_text TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS tg_wrong_answers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tg_id INTEGER NOT NULL,
                question_key TEXT NOT NULL,
                prompt TEXT NOT NULL,
                options_json TEXT NOT NULL,
                correct_index INTEGER NOT NULL,
                explanation TEXT NOT NULL DEFAULT '',
                topic_label TEXT NOT NULL DEFAULT 'Umumiy',
                wrong_count INTEGER NOT NULL DEFAULT 1,
                resolved INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL DEFAULT (datetime('now')),
                UNIQUE(tg_id, question_key)
            );

            CREATE TABLE IF NOT EXISTS tg_topic_stats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tg_id INTEGER NOT NULL,
                topic_label TEXT NOT NULL,
                total_cnt INTEGER NOT NULL DEFAULT 0,
                correct_cnt INTEGER NOT NULL DEFAULT 0,
                UNIQUE(tg_id, topic_label)
            );

            CREATE TABLE IF NOT EXISTS tg_srs_vocab (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tg_id INTEGER NOT NULL,
                word_id INTEGER NOT NULL REFERENCES vocabulary(id) ON DELETE CASCADE,
                mastery_level INTEGER NOT NULL DEFAULT 0,
                next_review_at INTEGER NOT NULL DEFAULT 0,
                correct_streak INTEGER NOT NULL DEFAULT 0,
                updated_at TEXT NOT NULL DEFAULT (datetime('now')),
                UNIQUE(tg_id, word_id)
            );

            CREATE TABLE IF NOT EXISTS tg_inline_sessions (
                session_id TEXT PRIMARY KEY,
                tg_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                quiz_kind TEXT NOT NULL,
                source_id INTEGER NOT NULL DEFAULT 0,
                questions_json TEXT NOT NULL,
                current_idx INTEGER NOT NULL DEFAULT 0,
                correct_cnt INTEGER NOT NULL DEFAULT 0,
                answered_cnt INTEGER NOT NULL DEFAULT 0,
                xp_earned INTEGER NOT NULL DEFAULT 0,
                wrong_topics_json TEXT NOT NULL DEFAULT '[]',
                created_at INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS custom_quizzes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                owner_tg_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                question_count INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT (datetime('now'))
            );

            CREATE TABLE IF NOT EXISTS custom_quiz_questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quiz_id INTEGER NOT NULL REFERENCES custom_quizzes(id) ON DELETE CASCADE,
                prompt TEXT NOT NULL,
                options_json TEXT NOT NULL,
                correct_index INTEGER NOT NULL,
                explanation TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS tg_poll_map (
                poll_id TEXT PRIMARY KEY,
                tg_id INTEGER NOT NULL,
                quiz_kind TEXT NOT NULL,
                source_id INTEGER NOT NULL DEFAULT 0,
                correct_index INTEGER NOT NULL,
                prompt TEXT NOT NULL DEFAULT '',
                options_json TEXT NOT NULL DEFAULT '[]',
                explanation TEXT NOT NULL DEFAULT '',
                topic_label TEXT NOT NULL DEFAULT 'Umumiy',
                created_at INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS tg_poll_answers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                poll_id TEXT NOT NULL,
                tg_id INTEGER NOT NULL,
                chosen_option INTEGER NOT NULL,
                is_correct INTEGER NOT NULL,
                answered_at TEXT NOT NULL DEFAULT (datetime('now')),
                UNIQUE(poll_id, tg_id)
            );

            CREATE TABLE IF NOT EXISTS tg_magic_logins (
                token_hash TEXT PRIMARY KEY,
                code_hash TEXT NOT NULL,
                tg_id INTEGER NOT NULL,
                tg_handle TEXT NOT NULL,
                full_name TEXT NOT NULL,
                expires_at INTEGER NOT NULL,
                used INTEGER NOT NULL DEFAULT 0
            );

            CREATE INDEX IF NOT EXISTS idx_bot_units_cat ON bot_units(category_id, unit_number);
            CREATE INDEX IF NOT EXISTS idx_bot_questions_unit ON bot_questions(unit_id);
            """
        )
        _ensure_column(conn, "bot_units", "rule_uz", "TEXT NOT NULL DEFAULT ''")
        _ensure_column(conn, "tg_users", "last_nudge_at", "INTEGER NOT NULL DEFAULT 0")
        _ensure_column(conn, "tg_users", "last_active_day", "TEXT NOT NULL DEFAULT ''")
        _ensure_column(conn, "tg_poll_map", "prompt", "TEXT NOT NULL DEFAULT ''")
        _ensure_column(conn, "tg_poll_map", "options_json", "TEXT NOT NULL DEFAULT '[]'")
        _ensure_column(conn, "tg_poll_map", "explanation", "TEXT NOT NULL DEFAULT ''")
        _ensure_column(conn, "tg_poll_map", "topic_label", "TEXT NOT NULL DEFAULT 'Umumiy'")


def is_admin(tg_id: int) -> bool:
    return tg_id in get_bot_settings().admin_chat_ids


def has_full_access(_user: dict[str, Any] | None = None) -> bool:
    return True


def get_access(user_or_id: dict[str, Any] | int) -> dict[str, Any]:
    """What this learner may use.

    - premium: subscribed (vip_unlocked) or admin -> everything, AI without a
      daily limit, Top-50 leaderboard.
    - trial: the first TRIAL_DAYS days after joining -> AI (daily limit),
      premium lessons and the animated Mini App background.
    - after the trial without a subscription -> free lessons only, no AI,
      Top-5 leaderboard.
    """
    if isinstance(user_or_id, int):
        user = get_tg_user(user_or_id) or {"tg_id": user_or_id}
    else:
        user = user_or_id
    tg_id = int(user.get("tg_id") or 0)
    settings = get_bot_settings()
    premium = bool(user.get("vip_unlocked")) or tg_id in settings.admin_chat_ids
    joined_raw = str(user.get("joined_at") or "")
    try:
        joined = datetime.strptime(joined_raw[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
    except ValueError:
        joined = datetime.now(timezone.utc)
    trial_end = joined + timedelta(days=settings.trial_days)
    now = datetime.now(timezone.utc)
    trial_active = not premium and now < trial_end
    seconds_left = max(0, int((trial_end - now).total_seconds()))
    days_left = -(-seconds_left // 86400) if trial_active else 0  # round up
    return {
        "premium": premium,
        "trial_active": trial_active,
        "trial_days_left": days_left,
        "trial_ends_at": trial_end.astimezone(TASHKENT_TZ).strftime("%d.%m.%Y %H:%M"),
        "full_access": premium or trial_active,
        "leaderboard_limit": 50 if premium else 5,
        "categories": sorted(user_categories(tg_id)) if tg_id else [],
    }


def user_categories(tg_id: int) -> set[int]:
    """Sections bought one by one (the 49 000 so'm option)."""
    with db_session() as conn:
        rows = conn.execute("SELECT category_id FROM tg_category_access WHERE tg_id = ?", (tg_id,)).fetchall()
        return {int(r[0]) for r in rows}


def set_category_access(tg_id: int, category_id: int, unlocked: bool) -> bool:
    with db_session() as conn:
        if not conn.execute("SELECT 1 FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone():
            return False
        if unlocked:
            conn.execute(
                "INSERT OR IGNORE INTO tg_category_access (tg_id, category_id) VALUES (?, ?)", (tg_id, category_id)
            )
        else:
            conn.execute("DELETE FROM tg_category_access WHERE tg_id = ? AND category_id = ?", (tg_id, category_id))
        return True


def can_open_category(tg_id: int, category_id: int) -> bool:
    acc = get_access(tg_id)
    return bool(acc["full_access"]) or int(category_id) in set(acc["categories"])


def ai_daily_limit() -> int:
    raw = os.environ.get("AI_DAILY_LIMIT", "30").strip()
    return max(0, int(raw)) if raw.isdigit() else 30


def take_ai_question(tg_id: int) -> tuple[bool, int]:
    """Count one AI question for today. Returns (allowed, questions_left_today).

    Admins are not limited. The limit keeps the free Gemini quota (and any bill)
    under control; set AI_DAILY_LIMIT to change it.
    """
    if get_access(tg_id)["premium"]:
        return True, 999  # subscribers and admins: no daily limit
    limit = ai_daily_limit()
    day = _today_tashkent()
    with db_session() as conn:
        row = conn.execute("SELECT used FROM tg_ai_usage WHERE tg_id = ? AND day = ?", (tg_id, day)).fetchone()
        used = int(row["used"]) if row else 0
        if used >= limit:
            return False, 0
        conn.execute(
            """
            INSERT INTO tg_ai_usage (tg_id, day, used) VALUES (?, ?, 1)
            ON CONFLICT(tg_id, day) DO UPDATE SET used = used + 1
            """,
            (tg_id, day),
        )
        conn.execute("DELETE FROM tg_ai_usage WHERE day < date(?, '-7 days')", (day,))
        return True, limit - used - 1


def tts_daily_limit() -> int:
    raw = os.environ.get("TTS_DAILY_LIMIT", "60").strip()
    return max(0, int(raw)) if raw.isdigit() else 60


def take_tts_play(tg_id: int) -> tuple[bool, int]:
    """Count one pronunciation (MP3) for today. Returns (allowed, plays_left_today).

    Pro subscribers and admins are not limited; everyone else gets
    TTS_DAILY_LIMIT plays a day (60 by default).
    """
    if get_access(tg_id)["premium"]:
        return True, 999
    limit = tts_daily_limit()
    day = _today_tashkent()
    with db_session() as conn:
        row = conn.execute("SELECT used FROM tg_tts_usage WHERE tg_id = ? AND day = ?", (tg_id, day)).fetchone()
        used = int(row["used"]) if row else 0
        if used >= limit:
            return False, 0
        conn.execute(
            """
            INSERT INTO tg_tts_usage (tg_id, day, used) VALUES (?, ?, 1)
            ON CONFLICT(tg_id, day) DO UPDATE SET used = used + 1
            """,
            (tg_id, day),
        )
        conn.execute("DELETE FROM tg_tts_usage WHERE day < date(?, '-7 days')", (day,))
        return True, limit - used - 1


def refund_tts_play(tg_id: int) -> None:
    with db_session() as conn:
        conn.execute(
            "UPDATE tg_tts_usage SET used = MAX(0, used - 1) WHERE tg_id = ? AND day = ?",
            (tg_id, _today_tashkent()),
        )


def refund_ai_question(tg_id: int) -> None:
    """Give the question back when the AI failed to answer."""
    with db_session() as conn:
        conn.execute(
            "UPDATE tg_ai_usage SET used = MAX(0, used - 1) WHERE tg_id = ? AND day = ?",
            (tg_id, _today_tashkent()),
        )


def _today_tashkent() -> str:
    return datetime.now(TASHKENT_TZ).strftime("%Y-%m-%d")


def _yesterday_tashkent() -> str:
    return (datetime.now(TASHKENT_TZ) - timedelta(days=1)).strftime("%Y-%m-%d")


def _touch_streak(conn, tg_id: int) -> None:
    today = _today_tashkent()
    row = conn.execute("SELECT last_active_day, streak_days FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone()
    if not row:
        return
    last_day = row["last_active_day"] or ""
    if last_day == today:
        conn.execute("UPDATE tg_users SET last_active_at = datetime('now') WHERE tg_id = ?", (tg_id,))
        return
    new_streak = (row["streak_days"] + 1) if last_day == _yesterday_tashkent() else max(1, row["streak_days"] if not last_day else 1)
    conn.execute(
        "UPDATE tg_users SET last_active_day = ?, streak_days = ?, last_active_at = datetime('now') WHERE tg_id = ?",
        (today, new_streak, tg_id),
    )


def upsert_tg_user(
    tg_id: int,
    username: str | None,
    first_name: str | None,
    referred_by: int | None = None,
) -> tuple[dict[str, Any], int | None]:
    clean_uname = (username or "").strip().lstrip("@").lower()
    clean_name = (first_name or "Learner").strip()[:80]
    credited_referrer: int | None = None
    today = _today_tashkent()

    with db_session() as conn:
        existing = conn.execute("SELECT * FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone()
        if existing:
            conn.execute(
                "UPDATE tg_users SET username = ?, first_name = ?, last_active_at = datetime('now') WHERE tg_id = ?",
                (clean_uname, clean_name, tg_id),
            )
            _touch_streak(conn, tg_id)
            row = dict(conn.execute("SELECT * FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone())
            return row, None

        valid_ref: int | None = None
        if referred_by and referred_by != tg_id:
            ref_exists = conn.execute("SELECT tg_id FROM tg_users WHERE tg_id = ?", (referred_by,)).fetchone()
            if ref_exists:
                valid_ref = referred_by

        is_admin_user = 1 if tg_id in get_bot_settings().admin_chat_ids else 0
        conn.execute(
            """
            INSERT OR IGNORE INTO tg_users (tg_id, username, first_name, referred_by, vip_unlocked, xp, streak_days, last_active_day)
            VALUES (?, ?, ?, ?, ?, 50, 1, ?)
            """,
            (tg_id, clean_uname, clean_name, valid_ref, is_admin_user, today),
        )
        conn.execute(
            "UPDATE tg_users SET username = ?, first_name = ?, last_active_at = datetime('now') WHERE tg_id = ?",
            (clean_uname, clean_name, tg_id),
        )

        if valid_ref:
            try:
                conn.execute(
                    "INSERT INTO tg_referrals (referrer_id, referred_id) VALUES (?, ?)",
                    (valid_ref, tg_id),
                )
                conn.execute(
                    "UPDATE tg_users SET referral_count = referral_count + 1, xp = xp + 50 WHERE tg_id = ?",
                    (valid_ref,),
                )
                credited_referrer = valid_ref
            except Exception:
                credited_referrer = None

        row = dict(conn.execute("SELECT * FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone())
        return row, credited_referrer


def get_tg_user(tg_id: int) -> dict[str, Any] | None:
    with db_session() as conn:
        row = conn.execute("SELECT * FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone()
        return dict(row) if row else None


def create_web_login_code(tg_id: int, username: str | None, first_name: str | None) -> tuple[str, str, str]:
    clean_uname = (username or "").strip().lstrip("@").lower()
    handle = f"@{clean_uname}" if clean_uname else f"@tg_{tg_id}"
    full_name = (first_name or "Telegram Student").strip()[:80]
    code = f"{secrets.randbelow(900000) + 100000}"
    magic_token = secrets.token_urlsafe(24)
    expires_at = int(time.time()) + 300

    code_hash = hash_token_secret(f"{handle}:{code}")
    magic_hash = hash_token_secret(magic_token)

    with db_session() as conn:
        conn.execute("DELETE FROM telegram_otps WHERE telegram_handle = ?", (handle,))
        conn.execute(
            """
            INSERT INTO telegram_otps (code_hash, telegram_handle, full_name, failed_attempts, expires_at, used)
            VALUES (?, ?, ?, 0, ?, 0)
            """,
            (code_hash, handle, full_name, expires_at),
        )
        conn.execute("DELETE FROM tg_magic_logins WHERE tg_id = ? OR expires_at < ?", (tg_id, int(time.time())))
        conn.execute(
            """
            INSERT INTO tg_magic_logins (token_hash, code_hash, tg_id, tg_handle, full_name, expires_at, used)
            VALUES (?, ?, ?, ?, ?, ?, 0)
            """,
            (magic_hash, hash_token_secret(code), tg_id, handle, full_name, expires_at),
        )

    return code, magic_token, handle


def get_player_rank_badge(xp: int) -> str:
    if xp >= 1200:
        return "👑 Fluent Legend"
    if xp >= 600:
        return "🏆 IELTS 8.5 Pro"
    if xp >= 250:
        return "🎓 C1 Scholar"
    if xp >= 100:
        return "📘 B2 Challenger"
    return "🌱 Explorer"


MIN_ANSWERS_FOR_ESTIMATE = 10


def estimate_cefr_and_ielts(correct: int, answered: int) -> tuple[str, int, str]:
    """Rough CEFR/IELTS guess from overall accuracy.

    A handful of answers says nothing about a learner's level (1/1 used to
    report "C2 · Band 8.5"), so no level is given until there are at least
    MIN_ANSWERS_FOR_ESTIMATE answers.
    """
    if answered <= 0:
        return "Hali aniqlanmagan", 0, "—"
    pct = round(correct / answered * 100)
    if answered < MIN_ANSWERS_FOR_ESTIMATE:
        return "Hali aniqlanmagan", pct, "—"
    if pct >= 90:
        return "C2 · Mastery", pct, "Band 8.5"
    if pct >= 76:
        return "C1 · Advanced", pct, "Band 7.5"
    if pct >= 58:
        return "B2 · Upper-Intermediate", pct, "Band 6.5"
    if pct >= 40:
        return "B1 · Intermediate", pct, "Band 5.5"
    return "A2–B1 · Boshlang'ich asos", pct, "Band 4.5–5.0"


def get_user_rank_and_stats(tg_id: int) -> tuple[dict[str, Any], int, int]:
    with db_session() as conn:
        user = dict(conn.execute("SELECT * FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone())
        higher = conn.execute(
            "SELECT COUNT(*) FROM tg_users WHERE xp > ? AND tg_id != ?", (user["xp"], GUEST_TG_ID)
        ).fetchone()[0]
        total_users = conn.execute("SELECT COUNT(*) FROM tg_users WHERE tg_id != ?", (GUEST_TG_ID,)).fetchone()[0]
        return user, int(higher) + 1, int(total_users)


def get_topic_breakdown(tg_id: int) -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT topic_label, total_cnt, correct_cnt,
                   CAST(ROUND(100.0 * correct_cnt / MAX(total_cnt, 1)) AS INTEGER) AS pct
            FROM tg_topic_stats
            WHERE tg_id = ?
            ORDER BY pct ASC, total_cnt DESC
            """,
            (tg_id,),
        ).fetchall()
        return [dict(r) for r in rows]


def get_leaderboard(limit: int = 10) -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT tg_id, username, first_name, xp, correct_count, answered_count, streak_days
            FROM tg_users
            WHERE tg_id != ?
            ORDER BY xp DESC, correct_count DESC, tg_id ASC
            LIMIT ?
            """,
            (GUEST_TG_ID, limit),
        ).fetchall()
        return [dict(r) for r in rows]


def get_admin_overview() -> dict[str, Any]:
    with db_session() as conn:
        tg_total = conn.execute("SELECT COUNT(*) FROM tg_users").fetchone()[0]
        polls_total = conn.execute("SELECT COUNT(*) FROM tg_poll_answers").fetchone()[0]
        custom_total = conn.execute("SELECT COUNT(*) FROM custom_quizzes").fetchone()[0]
        bot_q = conn.execute("SELECT COUNT(*) FROM bot_questions").fetchone()[0]
        cards_cnt = conn.execute("SELECT COUNT(*) FROM english_cards").fetchone()[0]
        srs_cnt = conn.execute("SELECT COUNT(*) FROM tg_srs_vocab").fetchone()[0]
        return {
            "tg_users": tg_total,
            "polls_answered": polls_total,
            "custom_quizzes": custom_total,
            "bot_questions": bot_q,
            "english_cards": cards_cnt,
            "srs_reviews": srs_cnt,
        }


def list_bot_categories() -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT c.id, c.slug, c.title, c.description,
                   (SELECT COUNT(*) FROM bot_questions bq
                    JOIN bot_units bu ON bu.id = bq.unit_id
                    WHERE bu.category_id = c.id) AS q_count
            FROM bot_categories c
            ORDER BY c.sort_order ASC, c.id ASC
            """
        ).fetchall()
        return [dict(r) for r in rows]


def get_bot_category(cat_id: int) -> dict[str, Any] | None:
    with db_session() as conn:
        row = conn.execute("SELECT * FROM bot_categories WHERE id = ?", (cat_id,)).fetchone()
        return dict(row) if row else None


def list_category_units(cat_id: int) -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT u.id, u.category_id, u.unit_number, u.title, u.is_free, u.rule_uz,
                   (SELECT COUNT(*) FROM bot_questions q WHERE q.unit_id = u.id) AS q_count
            FROM bot_units u
            WHERE u.category_id = ?
            ORDER BY u.unit_number ASC
            """,
            (cat_id,),
        ).fetchall()
        return [dict(r) for r in rows]


def get_bot_unit(unit_id: int) -> dict[str, Any] | None:
    with db_session() as conn:
        row = conn.execute(
            """
            SELECT u.*, c.title AS category_title
            FROM bot_units u
            JOIN bot_categories c ON c.id = u.category_id
            WHERE u.id = ?
            """,
            (unit_id,),
        ).fetchone()
        return dict(row) if row else None


def _row_to_question(r: Any) -> dict[str, Any]:
    d = dict(r)
    d["options"] = json.loads(d.pop("options_json"))
    return d


def get_bot_unit_questions(unit_id: int) -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT bq.*, bc.title AS topic_label
            FROM bot_questions bq
            JOIN bot_units bu ON bu.id = bq.unit_id
            JOIN bot_categories bc ON bc.id = bu.category_id
            WHERE bq.unit_id = ?
            ORDER BY bq.id ASC
            """,
            (unit_id,),
        ).fetchall()
        return [_row_to_question(r) for r in rows]


def _free_filter(free_only: bool, keyword: str) -> str:
    """SQL condition limiting questions to free units (the 50-question free tier)."""
    return f"{keyword} bu.is_free = 1" if free_only else ""


def get_diagnostic_20_questions(free_only: bool = False) -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            f"""
            SELECT bq.*, bc.title AS topic_label
            FROM bot_questions bq
            JOIN bot_units bu ON bu.id = bq.unit_id
            JOIN bot_categories bc ON bc.id = bu.category_id
            {_free_filter(free_only, "WHERE")}
            ORDER BY RANDOM()
            LIMIT 20
            """
        ).fetchall()
        return [_row_to_question(r) for r in rows]


def get_daily_10_questions(free_only: bool = False) -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            f"""
            SELECT bq.*, bc.title AS topic_label
            FROM bot_questions bq
            JOIN bot_units bu ON bu.id = bq.unit_id
            JOIN bot_categories bc ON bc.id = bu.category_id
            {_free_filter(free_only, "WHERE")}
            ORDER BY RANDOM()
            LIMIT 10
            """
        ).fetchall()
        return [_row_to_question(r) for r in rows]


def get_marathon_50_questions(free_only: bool = False) -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            f"""
            SELECT bq.*, bc.title AS topic_label
            FROM bot_questions bq
            JOIN bot_units bu ON bu.id = bq.unit_id
            JOIN bot_categories bc ON bc.id = bu.category_id
            {_free_filter(free_only, "WHERE")}
            ORDER BY RANDOM()
            LIMIT 50
            """
        ).fetchall()
        return [_row_to_question(r) for r in rows]


def get_smart_adaptive_questions(tg_id: int, limit: int = 10, free_only: bool = False) -> tuple[str, list[dict[str, Any]]]:
    selected: list[dict[str, Any]] = []
    seen_prompts: set[str] = set()

    errs = list_error_notebook(tg_id, limit=min(5, limit))
    for e in errs:
        selected.append(e)
        seen_prompts.add(e["prompt"])

    topics = get_topic_breakdown(tg_id)
    focus_topic = topics[0]["topic_label"] if topics else None

    with db_session() as conn:
        if focus_topic and len(selected) < limit:
            weak_rows = conn.execute(
                f"""
                SELECT bq.*, bc.title AS topic_label
                FROM bot_questions bq
                JOIN bot_units bu ON bu.id = bq.unit_id
                JOIN bot_categories bc ON bc.id = bu.category_id
                WHERE bc.title = ? {_free_filter(free_only, "AND")}
                ORDER BY RANDOM()
                LIMIT ?
                """,
                (focus_topic, limit),
            ).fetchall()
            for r in weak_rows:
                q = _row_to_question(r)
                if q["prompt"] not in seen_prompts and len(selected) < limit:
                    selected.append(q)
                    seen_prompts.add(q["prompt"])

        if len(selected) < limit:
            extra_rows = conn.execute(
                f"""
                SELECT bq.*, bc.title AS topic_label
                FROM bot_questions bq
                JOIN bot_units bu ON bu.id = bq.unit_id
                JOIN bot_categories bc ON bc.id = bu.category_id
                {_free_filter(free_only, "WHERE")}
                ORDER BY RANDOM()
                LIMIT ?
                """,
                (limit * 2,),
            ).fetchall()
            for r in extra_rows:
                q = _row_to_question(r)
                if q["prompt"] not in seen_prompts and len(selected) < limit:
                    selected.append(q)
                    seen_prompts.add(q["prompt"])

    if errs and focus_topic:
        label = f"Smart Adaptive ({focus_topic[:24]})"
    elif focus_topic:
        label = f"Zaif mavzu mashqi: {focus_topic[:28]}"
    else:
        label = "Smart Sprint (C1 & IELTS Mix)"
    return label, selected


def list_english_cards(kind: str | None = None) -> list[dict[str, Any]]:
    with db_session() as conn:
        if kind and kind != "all":
            rows = conn.execute(
                "SELECT * FROM english_cards WHERE kind = ? ORDER BY id ASC", (kind,)
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM english_cards ORDER BY id ASC").fetchall()
        return [dict(r) for r in rows]


def search_english_cards(query: str) -> list[dict[str, Any]]:
    q = f"%{query.strip().lower()}%"
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT * FROM english_cards
            WHERE LOWER(term_en) LIKE ? OR LOWER(short_uz) LIKE ? OR LOWER(explanation_uz) LIKE ?
            ORDER BY id ASC
            LIMIT 12
            """,
            (q, q, q),
        ).fetchall()
        return [dict(r) for r in rows]


def _question_key(prompt: str) -> str:
    return hashlib.sha1(prompt.strip().encode("utf-8")).hexdigest()[:20]


def _apply_answer_metrics(
    conn,
    tg_id: int,
    username: str | None,
    first_name: str | None,
    is_correct: bool,
    prompt: str,
    options: list[str],
    correct_index: int,
    explanation: str,
    topic_label: str,
) -> int:
    existing_user = conn.execute("SELECT tg_id FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone()
    if not existing_user:
        is_admin_user = 1 if tg_id in get_bot_settings().admin_chat_ids else 0
        conn.execute(
            """
            INSERT OR IGNORE INTO tg_users (tg_id, username, first_name, vip_unlocked, xp, streak_days, last_active_day)
            VALUES (?, ?, ?, ?, 50, 1, ?)
            """,
            (tg_id, (username or "").strip().lstrip("@").lower(), (first_name or "Learner").strip()[:80], is_admin_user, _today_tashkent()),
        )

    _touch_streak(conn, tg_id)
    xp_gain = 15 if is_correct else 3
    cor_int = 1 if is_correct else 0

    conn.execute(
        """
        UPDATE tg_users
        SET xp = xp + ?,
            answered_count = answered_count + 1,
            correct_count = correct_count + ?,
            last_active_at = datetime('now')
        WHERE tg_id = ?
        """,
        (xp_gain, cor_int, tg_id),
    )

    topic = (topic_label or "Umumiy")[:80]
    conn.execute(
        """
        INSERT INTO tg_topic_stats (tg_id, topic_label, total_cnt, correct_cnt)
        VALUES (?, ?, 1, ?)
        ON CONFLICT(tg_id, topic_label) DO UPDATE SET
            total_cnt = total_cnt + 1,
            correct_cnt = correct_cnt + excluded.correct_cnt
        """,
        (tg_id, topic, cor_int),
    )

    if prompt and options:
        qkey = _question_key(prompt)
        if not is_correct:
            conn.execute(
                """
                INSERT INTO tg_wrong_answers
                    (tg_id, question_key, prompt, options_json, correct_index, explanation, topic_label, wrong_count, resolved)
                VALUES (?, ?, ?, ?, ?, ?, ?, 1, 0)
                ON CONFLICT(tg_id, question_key) DO UPDATE SET
                    wrong_count = wrong_count + 1,
                    resolved = 0,
                    updated_at = datetime('now')
                """,
                (tg_id, qkey, prompt[:295], json.dumps(options, ensure_ascii=False), correct_index, explanation[:195], topic),
            )
        else:
            conn.execute(
                "UPDATE tg_wrong_answers SET resolved = 1, updated_at = datetime('now') WHERE tg_id = ? AND question_key = ?",
                (tg_id, qkey),
            )
    return xp_gain


def resolve_answer_key(tg_id: int, prompt: str, options: list[str] | None = None) -> dict[str, Any] | None:
    """Look up the real answer for a question the Mini App sent back.

    The Mini App used to send its own correct_index, so anyone could post
    chosen == correct and collect unlimited XP. The key now comes from the
    question banks this user can see: the shared bank, their own custom
    quizzes and their error notebook.
    """
    text = (prompt or "").strip()
    if not text:
        return None
    with db_session() as conn:
        rows = conn.execute(
            "SELECT options_json, correct_index, explanation FROM bot_questions WHERE prompt = ?",
            (text,),
        ).fetchall()
        # Two questions can share a prompt (e.g. added in the Admin Studio):
        # prefer the one whose options match what the learner saw.
        row = None
        if rows:
            wanted = [str(o).strip() for o in (options or [])]
            row = next((r for r in rows if json.loads(r["options_json"] or "[]") == wanted), rows[0])
        if not row:
            row = conn.execute(
                """
                SELECT cq.options_json, cq.correct_index, cq.explanation
                FROM custom_quiz_questions cq
                JOIN custom_quizzes q ON q.id = cq.quiz_id
                WHERE cq.prompt = ? AND q.owner_tg_id = ?
                LIMIT 1
                """,
                (text, tg_id),
            ).fetchone()
        if not row:
            row = conn.execute(
                """
                SELECT options_json, correct_index, explanation FROM tg_wrong_answers
                WHERE tg_id = ? AND (prompt = ? OR question_key = ?)
                LIMIT 1
                """,
                (tg_id, text[:295], _question_key(text)),
            ).fetchone()
        if not row:
            return None
        return {
            "options": json.loads(row["options_json"] or "[]"),
            "correct_index": int(row["correct_index"]),
            "explanation": row["explanation"] or "",
        }


def record_poll_dispatch(
    poll_id: str,
    tg_id: int,
    quiz_kind: str,
    source_id: int,
    correct_index: int,
    prompt: str = "",
    options: list[str] | None = None,
    explanation: str = "",
    topic_label: str = "Umumiy",
) -> None:
    with db_session() as conn:
        conn.execute(
            """
            INSERT OR REPLACE INTO tg_poll_map
                (poll_id, tg_id, quiz_kind, source_id, correct_index, prompt, options_json, explanation, topic_label, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                poll_id,
                tg_id,
                quiz_kind,
                source_id,
                correct_index,
                prompt[:295],
                json.dumps(options or [], ensure_ascii=False),
                explanation[:195],
                topic_label[:80],
                int(time.time()),
            ),
        )


def record_poll_answer(
    poll_id: str,
    tg_id: int,
    username: str | None,
    first_name: str | None,
    chosen_option: int,
) -> dict[str, Any] | None:
    with db_session() as conn:
        pmap = conn.execute("SELECT * FROM tg_poll_map WHERE poll_id = ?", (poll_id,)).fetchone()
        if not pmap:
            return None
        already = conn.execute(
            "SELECT id FROM tg_poll_answers WHERE poll_id = ? AND tg_id = ?", (poll_id, tg_id)
        ).fetchone()
        if already:
            return None

        is_correct = int(chosen_option) == int(pmap["correct_index"])
        conn.execute(
            "INSERT INTO tg_poll_answers (poll_id, tg_id, chosen_option, is_correct) VALUES (?, ?, ?, ?)",
            (poll_id, tg_id, chosen_option, 1 if is_correct else 0),
        )
        opts = json.loads(pmap["options_json"] or "[]")
        xp_gain = _apply_answer_metrics(
            conn,
            tg_id=tg_id,
            username=username,
            first_name=first_name,
            is_correct=is_correct,
            prompt=pmap["prompt"] or "",
            options=opts,
            correct_index=int(pmap["correct_index"]),
            explanation=pmap["explanation"] or "",
            topic_label=pmap["topic_label"] or "Umumiy",
        )
        return {"is_correct": is_correct, "xp_gain": xp_gain, "topic_label": pmap["topic_label"] or "Umumiy"}


def create_inline_quiz_session(
    tg_id: int,
    title: str,
    quiz_kind: str,
    source_id: int,
    questions: list[dict[str, Any]],
) -> str:
    sid = secrets.token_urlsafe(8)
    now = int(time.time())
    with db_session() as conn:
        conn.execute("DELETE FROM tg_inline_sessions WHERE created_at < ?", (now - 86400,))
        conn.execute(
            """
            INSERT INTO tg_inline_sessions
                (session_id, tg_id, title, quiz_kind, source_id, questions_json, current_idx, correct_cnt, answered_cnt, xp_earned, wrong_topics_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, 0, '[]', ?)
            """,
            (sid, tg_id, title[:80], quiz_kind, source_id, json.dumps(questions, ensure_ascii=False), now),
        )
    return sid


def get_inline_quiz_session(session_id: str) -> dict[str, Any] | None:
    with db_session() as conn:
        row = conn.execute("SELECT * FROM tg_inline_sessions WHERE session_id = ?", (session_id,)).fetchone()
        if not row:
            return None
        d = dict(row)
        d["questions"] = json.loads(d.pop("questions_json"))
        d["wrong_topics"] = json.loads(d.pop("wrong_topics_json"))
        return d


def submit_inline_quiz_answer(
    session_id: str,
    tg_id: int,
    username: str | None,
    first_name: str | None,
    q_idx: int,
    chosen_option: int,
) -> dict[str, Any] | None:
    with db_session() as conn:
        row = conn.execute("SELECT * FROM tg_inline_sessions WHERE session_id = ?", (session_id,)).fetchone()
        if not row:
            return None
        questions = json.loads(row["questions_json"])
        if q_idx < 0 or q_idx >= len(questions) or row["current_idx"] != q_idx:
            return None

        q = questions[q_idx]
        correct_idx = int(q["correct_index"])
        is_correct = chosen_option == correct_idx
        topic_label = q.get("topic_label") or row["title"]
        wrong_topics = json.loads(row["wrong_topics_json"])
        if not is_correct and topic_label not in wrong_topics:
            wrong_topics.append(topic_label)

        xp_gain = _apply_answer_metrics(
            conn,
            tg_id=tg_id,
            username=username,
            first_name=first_name,
            is_correct=is_correct,
            prompt=q["prompt"],
            options=q["options"],
            correct_index=correct_idx,
            explanation=q.get("explanation") or "",
            topic_label=topic_label,
        )

        new_correct = row["correct_cnt"] + (1 if is_correct else 0)
        new_answered = row["answered_cnt"] + 1
        new_xp = row["xp_earned"] + xp_gain
        next_idx = q_idx + 1

        conn.execute(
            """
            UPDATE tg_inline_sessions
            SET current_idx = ?, correct_cnt = ?, answered_cnt = ?, xp_earned = ?, wrong_topics_json = ?
            WHERE session_id = ?
            """,
            (next_idx, new_correct, new_answered, new_xp, json.dumps(wrong_topics, ensure_ascii=False), session_id),
        )
        return {
            "question": q,
            "chosen": chosen_option,
            "correct_idx": correct_idx,
            "is_correct": is_correct,
            "xp_gain": xp_gain,
            "answered_cnt": new_answered,
            "correct_cnt": new_correct,
            "total": len(questions),
            "total_xp_session": new_xp,
            "has_next": next_idx < len(questions),
            "next_idx": next_idx,
            "wrong_topics": wrong_topics,
            "title": row["title"],
            "quiz_kind": row["quiz_kind"],
            "source_id": row["source_id"],
        }


def list_srs_vocabulary(tg_id: int) -> list[dict[str, Any]]:
    now = int(time.time())
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT v.id, v.word, v.ipa, v.part_of_speech, v.translation_uz,
                   v.definition_en, v.example_en, v.example_uz, u.title_uz AS unit_title,
                   COALESCE(s.mastery_level, 0) AS mastery_level,
                   COALESCE(s.next_review_at, 0) AS next_review_at
            FROM vocabulary v
            JOIN units u ON u.id = v.unit_id
            LEFT JOIN tg_srs_vocab s ON s.word_id = v.id AND s.tg_id = ?
            ORDER BY
                CASE WHEN COALESCE(s.next_review_at, 0) <= ? THEN 0 ELSE 1 END,
                COALESCE(s.mastery_level, 0) ASC,
                v.id ASC
            """,
            (tg_id, now),
        ).fetchall()
        return [dict(r) for r in rows]


def record_srs_review(tg_id: int, word_id: int, remembered: bool) -> dict[str, int]:
    now = int(time.time())
    intervals = [3600, 86400, 3 * 86400, 7 * 86400, 14 * 86400]
    with db_session() as conn:
        existing = conn.execute(
            "SELECT mastery_level, correct_streak FROM tg_srs_vocab WHERE tg_id = ? AND word_id = ?",
            (tg_id, word_id),
        ).fetchone()
        lvl = existing["mastery_level"] if existing else 0
        streak = existing["correct_streak"] if existing else 0

        if remembered:
            new_lvl = min(4, lvl + 1)
            new_streak = streak + 1
            next_at = now + intervals[new_lvl]
            xp = 10
        else:
            new_lvl = 0
            new_streak = 0
            next_at = now + 600
            xp = 3

        conn.execute(
            """
            INSERT INTO tg_srs_vocab (tg_id, word_id, mastery_level, next_review_at, correct_streak)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(tg_id, word_id) DO UPDATE SET
                mastery_level = excluded.mastery_level,
                next_review_at = excluded.next_review_at,
                correct_streak = excluded.correct_streak,
                updated_at = datetime('now')
            """,
            (tg_id, word_id, new_lvl, next_at, new_streak),
        )
        conn.execute("UPDATE tg_users SET xp = xp + ? WHERE tg_id = ?", (xp, tg_id))
        _touch_streak(conn, tg_id)
        return {"mastery_level": new_lvl, "xp": xp}


def count_srs_mastered(tg_id: int) -> int:
    with db_session() as conn:
        return int(
            conn.execute(
                "SELECT COUNT(*) FROM tg_srs_vocab WHERE tg_id = ? AND mastery_level >= 1", (tg_id,)
            ).fetchone()[0]
        )


def count_pending_errors(tg_id: int) -> int:
    with db_session() as conn:
        return int(
            conn.execute(
                "SELECT COUNT(*) FROM tg_wrong_answers WHERE tg_id = ? AND resolved = 0", (tg_id,)
            ).fetchone()[0]
        )


def list_error_notebook(tg_id: int, limit: int = 20) -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT id, prompt, options_json, correct_index, explanation, topic_label, wrong_count
            FROM tg_wrong_answers
            WHERE tg_id = ? AND resolved = 0
            ORDER BY wrong_count DESC, id DESC
            LIMIT ?
            """,
            (tg_id, limit),
        ).fetchall()
        return [_row_to_question(r) for r in rows]


def clear_all_errors(tg_id: int) -> int:
    with db_session() as conn:
        res = conn.execute("UPDATE tg_wrong_answers SET resolved = 1 WHERE tg_id = ? AND resolved = 0", (tg_id,))
        return int(res.rowcount)


def save_custom_quiz(owner_tg_id: int, title: str, questions: list[dict[str, Any]]) -> int:
    clean_title = title.strip()[:80] or "Mening quizim"
    capped = questions[:200]
    with db_session() as conn:
        cur = conn.execute(
            "INSERT INTO custom_quizzes (owner_tg_id, title, question_count) VALUES (?, ?, ?)",
            (owner_tg_id, clean_title, len(capped)),
        )
        qid = cur.lastrowid
        for q in capped:
            conn.execute(
                """
                INSERT INTO custom_quiz_questions (quiz_id, prompt, options_json, correct_index, explanation)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    qid,
                    q["prompt"][:295],
                    json.dumps([opt[:98] for opt in q["options"][:4]]),
                    int(q["correct_index"]),
                    q.get("explanation", "")[:195],
                ),
            )
        return int(qid)


def list_custom_quizzes(owner_tg_id: int) -> list[dict[str, Any]]:
    with db_session() as conn:
        rows = conn.execute(
            "SELECT * FROM custom_quizzes WHERE owner_tg_id = ? ORDER BY id DESC LIMIT 25",
            (owner_tg_id,),
        ).fetchall()
        return [dict(r) for r in rows]


def get_custom_quiz_with_questions(quiz_id: int) -> tuple[dict[str, Any] | None, list[dict[str, Any]]]:
    with db_session() as conn:
        qz = conn.execute("SELECT * FROM custom_quizzes WHERE id = ?", (quiz_id,)).fetchone()
        if not qz:
            return None, []
        rows = conn.execute(
            "SELECT * FROM custom_quiz_questions WHERE quiz_id = ? ORDER BY id ASC", (quiz_id,)
        ).fetchall()
        return dict(qz), [_row_to_question(r) for r in rows]


def delete_custom_quiz(quiz_id: int, owner_tg_id: int) -> bool:
    with db_session() as conn:
        res = conn.execute(
            "DELETE FROM custom_quizzes WHERE id = ? AND owner_tg_id = ?",
            (quiz_id, owner_tg_id),
        )
        return res.rowcount > 0



def list_inactive_users_for_nudge(idle_minutes: int = 20, cooldown_hours: int = 6) -> list[dict[str, Any]]:
    now = int(time.time())
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT tg_id, first_name, xp, streak_days
            FROM tg_users
            WHERE tg_id > 0 AND tg_id != 99000001
              AND strftime('%s', 'now') - strftime('%s', last_active_at) >= ?
              AND strftime('%s', 'now') - strftime('%s', last_active_at) <= 86400
              AND (? - COALESCE(last_nudge_at, 0)) >= ?
              -- one reminder per idle stretch: none yet since they were last active
              AND COALESCE(last_nudge_at, 0) < CAST(strftime('%s', last_active_at) AS INTEGER)
            LIMIT 25
            """,
            (idle_minutes * 60, now, cooldown_hours * 3600),
        ).fetchall()
        return [dict(r) for r in rows]


def mark_user_nudged(tg_id: int) -> None:
    now = int(time.time())
    with db_session() as conn:
        conn.execute("UPDATE tg_users SET last_nudge_at = ? WHERE tg_id = ?", (now, tg_id))


def set_user_vip(tg_id: int, unlocked: bool = True) -> bool:
    with db_session() as conn:
        res = conn.execute(
            "UPDATE tg_users SET vip_unlocked = ? WHERE tg_id = ?",
            (1 if unlocked else 0, tg_id),
        )
        return res.rowcount > 0


def award_bonus_xp(
    tg_id: int,
    amount: int = 25,
    *,
    claim_key: str | None = None,
    username: str | None = None,
    first_name: str | None = None,
) -> tuple[bool, int, int]:
    """Award capped milestone mini-game bonus XP (1..50).

    When `claim_key` is provided, guards against duplicate claims via `bot_meta`.
    Returns `(awarded, actual_xp_gain, total_xp)`.
    """
    safe_xp = max(1, min(50, int(amount)))
    with db_session() as conn:
        existing = conn.execute("SELECT xp FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone()
        if not existing:
            is_admin_user = 1 if tg_id in get_bot_settings().admin_chat_ids else 0
            conn.execute(
                """
                INSERT OR IGNORE INTO tg_users (tg_id, username, first_name, vip_unlocked, xp, streak_days, last_active_day)
                VALUES (?, ?, ?, ?, 50, 1, ?)
                """,
                (tg_id, (username or "").strip().lstrip("@").lower(), (first_name or "Learner").strip()[:80], is_admin_user, _today_tashkent()),
            )

        if claim_key:
            meta_key = f"gxp:{tg_id}:{claim_key[:72]}"
            already = conn.execute("SELECT 1 FROM bot_meta WHERE key = ?", (meta_key,)).fetchone()
            if already:
                row = conn.execute("SELECT xp FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone()
                return False, 0, int(row["xp"]) if row else 50
            conn.execute("INSERT INTO bot_meta (key, val) VALUES (?, ?)", (meta_key, str(safe_xp)))

        _touch_streak(conn, tg_id)
        conn.execute(
            "UPDATE tg_users SET xp = xp + ?, last_active_at = datetime('now') WHERE tg_id = ?",
            (safe_xp, tg_id),
        )
        row = conn.execute("SELECT xp FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone()
        return True, safe_xp, (int(row["xp"]) if row else safe_xp)
