"""Backup to Telegram and restore on a fresh container, against a fake Bot API."""
from __future__ import annotations

import asyncio
import sqlite3
from pathlib import Path

import httpx
import pytest

from app import config
from app.bot import db_backup


class FakeTelegram:
    def __init__(self) -> None:
        self.files: dict[str, bytes] = {}
        self.messages: dict[int, dict] = {}
        self.pinned: int | None = None
        self.next_id = 100

    def handler(self, request: httpx.Request) -> httpx.Response:
        path = request.url.path
        if path.startswith("/file/"):
            return httpx.Response(200, content=self.files[path.rsplit("/", 1)[-1]])
        method = path.rsplit("/", 1)[-1]
        if method == "sendDocument":
            body = request.read()
            start = body.index(b"\r\n\r\n", body.index(b'name="document"')) + 4
            end = body.index(b"\r\n--", start)
            self.next_id += 1
            fid = f"f{self.next_id}"
            self.files[fid] = body[start:end]
            name = body.split(b'filename="', 1)[1].split(b'"', 1)[0].decode()
            self.messages[self.next_id] = {"message_id": self.next_id, "document": {"file_id": fid, "file_name": name}}
            return self._ok({"message_id": self.next_id})
        form = dict(httpx.QueryParams(request.read().decode()))
        if method == "pinChatMessage":
            self.pinned = int(form["message_id"])
            return self._ok(True)
        if method == "deleteMessage":
            self.messages.pop(int(form["message_id"]), None)
            return self._ok(True)
        if method == "getChat":
            chat: dict = {"id": int(form["chat_id"])}
            if self.pinned in self.messages:
                chat["pinned_message"] = self.messages[self.pinned]
            return self._ok(chat)
        if method == "getFile":
            return self._ok({"file_path": f"documents/{form['file_id']}"})
        if method == "sendMessage":
            return self._ok({"message_id": 1})
        return httpx.Response(404, json={"ok": False, "description": method})

    @staticmethod
    def _ok(result) -> httpx.Response:
        return httpx.Response(200, json={"ok": True, "result": result})


@pytest.fixture()
def fake_tg(monkeypatch, tmp_path):
    tg = FakeTelegram()
    real_client = httpx.AsyncClient

    def client(*args, **kwargs):
        kwargs["transport"] = httpx.MockTransport(tg.handler)
        return real_client(*args, **kwargs)

    monkeypatch.setattr(db_backup.httpx, "AsyncClient", client)
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:abc")
    monkeypatch.setenv("DB_BACKUP_ENABLED", "true")
    monkeypatch.setenv("DB_BACKUP_CHAT_ID", "5394928008")
    monkeypatch.setattr(db_backup, "_state", db_backup._State())
    return tg


def _make_db(path: Path, xp: int) -> None:
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS tg_users (tg_id INTEGER PRIMARY KEY, xp INTEGER)")
    conn.execute("INSERT OR REPLACE INTO tg_users VALUES (1, ?)", (xp,))
    conn.commit()
    conn.close()


def test_backup_then_restore_on_fresh_container(fake_tg, monkeypatch, tmp_path) -> None:
    live = tmp_path / "live.db"
    _make_db(live, 83)
    monkeypatch.setattr(config, "DB_PATH", live)

    assert asyncio.run(db_backup.backup_now()) is True
    first = fake_tg.pinned
    # nothing changed -> no new upload
    assert asyncio.run(db_backup.backup_now()) is False

    _make_db(live, 120)
    assert asyncio.run(db_backup.backup_now()) is True
    assert fake_tg.pinned != first
    assert first not in fake_tg.messages  # old backup cleaned up
    assert len(fake_tg.messages) == 1

    # New container: empty disk, same Telegram chat
    fresh = tmp_path / "fresh" / "app.db"
    monkeypatch.setattr(config, "DB_PATH", fresh)
    monkeypatch.setattr(db_backup, "_state", db_backup._State())
    assert asyncio.run(db_backup.restore_latest_backup()) is True
    conn = sqlite3.connect(fresh)
    assert conn.execute("SELECT xp FROM tg_users WHERE tg_id = 1").fetchone()[0] == 120
    conn.close()


def test_restore_skips_when_local_db_exists(fake_tg, monkeypatch, tmp_path) -> None:
    live = tmp_path / "live.db"
    _make_db(live, 5)
    monkeypatch.setattr(config, "DB_PATH", live)
    assert asyncio.run(db_backup.restore_latest_backup()) is False


def test_restore_without_backup_starts_fresh(fake_tg, monkeypatch, tmp_path) -> None:
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "none.db")
    assert asyncio.run(db_backup.restore_latest_backup()) is False
    assert not (tmp_path / "none.db").exists()


def test_backup_disabled_without_opt_in(monkeypatch) -> None:
    monkeypatch.delenv("RENDER", raising=False)
    monkeypatch.delenv("DB_BACKUP_ENABLED", raising=False)
    assert db_backup.backup_enabled() is False
