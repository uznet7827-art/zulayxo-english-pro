"""Keep the SQLite database alive across Render restarts by backing it up to Telegram.

Render's free plan has no persistent disk: every deploy, restart or spin-down
starts the container with an empty filesystem, so the SQLite file (XP, streaks,
error notebook...) was lost. This module:

* on startup, if there is no local database yet, downloads the latest backup
  (the pinned document in the backup chat) and restores it;
* every BACKUP_INTERVAL_SECONDS, if the data changed, sends a gzipped copy of the
  database to the backup chat, pins it and deletes the previous backup message;
* on shutdown, sends one final backup.

It talks to the Bot API directly with httpx so it can run before the bot and
dispatcher are created. Changes made after the last backup (at most a few
minutes) can still be lost if the server is killed without a clean shutdown.

Environment variables:
  DB_BACKUP_ENABLED        "true"/"false" (default: true on Render, false elsewhere)
  DB_BACKUP_CHAT_ID        chat that keeps the backup (default: first ADMIN_CHAT_IDS)
  DB_BACKUP_INTERVAL_SECONDS  default 300
"""
from __future__ import annotations

import asyncio
import gzip
import hashlib
import logging
import os
import sqlite3
import tempfile
import time
from contextlib import suppress
from pathlib import Path
from typing import Any

import httpx

from .. import config
from .config import get_bot_settings

logger = logging.getLogger("linguapeak.backup")

BACKUP_PREFIX = "zulayxo-db-"
TELEGRAM_DOWNLOAD_LIMIT = 20 * 1024 * 1024  # getFile cannot download bigger files
API_BASE = "https://api.telegram.org"


class _State:
    last_hash: str = ""
    last_message_id: int | None = None
    size_warning_sent: bool = False


_state = _State()


def backup_enabled() -> bool:
    settings = get_bot_settings()
    default = "true" if os.environ.get("RENDER") else "false"
    return bool(settings.token) and os.environ.get("DB_BACKUP_ENABLED", default).strip().lower() == "true"


def backup_chat_id() -> int:
    raw = os.environ.get("DB_BACKUP_CHAT_ID", "").strip()
    if raw.lstrip("-").isdigit():
        return int(raw)
    return get_bot_settings().admin_chat_ids[0]


def backup_interval_seconds() -> int:
    raw = os.environ.get("DB_BACKUP_INTERVAL_SECONDS", "300").strip()
    return max(60, int(raw)) if raw.isdigit() else 300


async def _call(client: httpx.AsyncClient, token: str, method: str, **kwargs: Any) -> Any:
    res = await client.post(f"{API_BASE}/bot{token}/{method}", **kwargs)
    payload = res.json()
    if not payload.get("ok"):
        raise RuntimeError(f"{method} failed: {payload.get('description')}")
    return payload["result"]


def _snapshot_gz() -> bytes | None:
    """Consistent copy of the live database (safe while it is being written), gzipped."""
    db_path = Path(config.DB_PATH)
    if not db_path.exists():
        return None
    with tempfile.TemporaryDirectory() as tmp:
        copy_path = Path(tmp) / "snapshot.db"
        src = sqlite3.connect(db_path, timeout=15.0)
        dst = sqlite3.connect(copy_path)
        try:
            src.backup(dst)
        finally:
            dst.close()
            src.close()
        # mtime=0 so identical data gives identical bytes (and the same hash)
        return gzip.compress(copy_path.read_bytes(), compresslevel=6, mtime=0)


def _is_valid_sqlite(path: Path) -> bool:
    try:
        conn = sqlite3.connect(path)
        try:
            row = conn.execute("PRAGMA integrity_check").fetchone()
            has_users = conn.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='tg_users'"
            ).fetchone()
            return bool(row and row[0] == "ok" and has_users)
        finally:
            conn.close()
    except sqlite3.DatabaseError:
        return False


async def restore_latest_backup() -> bool:
    """Restore the pinned backup if this container has no database yet. Returns True if restored."""
    if not backup_enabled():
        return False
    db_path = Path(config.DB_PATH)
    if db_path.exists() and db_path.stat().st_size > 0:
        logger.info("Local database exists, backup restore skipped")
        return False

    token = get_bot_settings().token
    chat_id = backup_chat_id()
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            chat = await _call(client, token, "getChat", data={"chat_id": chat_id})
            pinned = chat.get("pinned_message") or {}
            doc = pinned.get("document") or {}
            if not str(doc.get("file_name", "")).startswith(BACKUP_PREFIX):
                logger.warning("No pinned database backup found in chat %s", chat_id)
                return False
            file_info = await _call(client, token, "getFile", data={"file_id": doc["file_id"]})
            res = await client.get(f"{API_BASE}/file/bot{token}/{file_info['file_path']}")
            res.raise_for_status()
            raw = gzip.decompress(res.content)
    except Exception:
        logger.exception("Database backup download failed; starting with a fresh database")
        return False

    db_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = db_path.with_name(db_path.name + ".restore")
    tmp_path.write_bytes(raw)
    if not _is_valid_sqlite(tmp_path):
        tmp_path.unlink(missing_ok=True)
        logger.error("Downloaded backup is not a valid database; starting fresh")
        return False
    for suffix in ("-wal", "-shm"):
        Path(str(db_path) + suffix).unlink(missing_ok=True)
    tmp_path.replace(db_path)
    _state.last_message_id = pinned.get("message_id")
    _state.last_hash = hashlib.sha256(gzip.compress(raw, compresslevel=6, mtime=0)).hexdigest()
    logger.info("Database restored from Telegram backup (%s bytes)", len(raw))
    return True


async def backup_now(reason: str = "davriy") -> bool:
    """Send a backup if the data changed since the last one. Returns True if one was sent."""
    if not backup_enabled():
        return False
    data = await asyncio.to_thread(_snapshot_gz)
    if not data:
        return False
    digest = hashlib.sha256(data).hexdigest()
    if digest == _state.last_hash:
        return False

    token = get_bot_settings().token
    chat_id = backup_chat_id()
    stamp = time.strftime("%Y%m%d-%H%M%S", time.gmtime())
    async with httpx.AsyncClient(timeout=120.0) as client:
        if len(data) >= TELEGRAM_DOWNLOAD_LIMIT and not _state.size_warning_sent:
            _state.size_warning_sent = True
            with suppress(Exception):
                await _call(
                    client, token, "sendMessage",
                    data={
                        "chat_id": chat_id,
                        "text": "⚠️ Baza zaxirasi 20 MB dan oshdi — Telegram uni qayta yuklab bera olmaydi. "
                                "Doimiy bazaga (Render Disk yoki PostgreSQL) o'tish vaqti keldi.",
                    },
                )
        msg = await _call(
            client, token, "sendDocument",
            data={
                "chat_id": chat_id,
                "caption": f"🗄 Baza zaxirasi ({reason}) · {stamp} UTC · {len(data) // 1024} KB\n"
                           "Bu xabarni o'chirmang va pindan olmang.",
                "disable_notification": "true",
            },
            files={"document": (f"{BACKUP_PREFIX}{stamp}.sqlite.gz", data, "application/gzip")},
        )
        await _call(
            client, token, "pinChatMessage",
            data={"chat_id": chat_id, "message_id": msg["message_id"], "disable_notification": "true"},
        )
        if _state.last_message_id and _state.last_message_id != msg["message_id"]:
            with suppress(Exception):
                await _call(
                    client, token, "deleteMessage",
                    data={"chat_id": chat_id, "message_id": _state.last_message_id},
                )
    _state.last_message_id = msg["message_id"]
    _state.last_hash = digest
    logger.info("Database backup sent (%s, %s bytes)", reason, len(data))
    return True


async def backup_worker() -> None:
    """Background loop: back up every few minutes while data keeps changing."""
    interval = backup_interval_seconds()
    while True:
        try:
            await asyncio.sleep(interval)
            await backup_now("davriy")
        except asyncio.CancelledError:
            break
        except Exception:
            logger.exception("Periodic database backup failed")
