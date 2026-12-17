"""AI tutor: model fallback, safe formatting, memory and the daily limit."""
from __future__ import annotations

import asyncio
import json

import httpx

from app.bot import ai_service, db
from app.database import init_db


def setup_module(_module) -> None:
    init_db()
    db.init_bot_tables()


def _fake_gemini(monkeypatch, handler) -> list[dict]:
    calls: list[dict] = []
    real_client = httpx.AsyncClient

    def wrapped(request: httpx.Request) -> httpx.Response:
        calls.append({"path": request.url.path, "body": json.loads(request.content), "key": request.headers.get("x-goog-api-key")})
        return handler(request)

    def client(*args, **kwargs):
        kwargs["transport"] = httpx.MockTransport(wrapped)
        return real_client(*args, **kwargs)

    monkeypatch.setattr(ai_service.httpx, "AsyncClient", client)
    return calls


def _reply(text: str) -> httpx.Response:
    return httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": text}]}}]})


def test_no_key_gives_clear_message(monkeypatch) -> None:
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    reply = asyncio.run(ai_service.ask_english_tutor("a va an farqi?"))
    assert reply.ok is False
    assert "GEMINI_API_KEY" in reply.html


def test_falls_back_when_model_is_gone_and_keeps_history(monkeypatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "k-123")
    monkeypatch.delenv("GEMINI_MODEL", raising=False)

    def handler(request: httpx.Request) -> httpx.Response:
        if "gemini-3.5-flash-lite" in request.url.path:
            return httpx.Response(404, json={"error": {"message": "not found"}})
        return _reply("**a** undosh tovushdan oldin: *a book* — bir kitob.\n- an apple <tag>")

    calls = _fake_gemini(monkeypatch, handler)
    history = [{"role": "user", "text": "salom"}, {"role": "model", "text": "Salom!"}]
    reply = asyncio.run(ai_service.ask_english_tutor("a va an farqi?", history))
    assert reply.ok is True
    assert [c["path"].split("/")[-1].split(":")[0] for c in calls] == ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]
    body = calls[-1]["body"]
    assert calls[-1]["key"] == "k-123"
    assert "system_instruction" in body and "A1" in body["system_instruction"]["parts"][0]["text"]
    assert [c["role"] for c in body["contents"]] == ["user", "model", "user"]
    # model markdown becomes safe Telegram HTML
    assert "<b>a</b>" in reply.html
    assert "<i>a book</i>" in reply.html
    assert "• an apple &lt;tag&gt;" in reply.html


def test_quota_error_is_reported(monkeypatch) -> None:
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    _fake_gemini(monkeypatch, lambda r: httpx.Response(429, json={}))
    reply = asyncio.run(ai_service.ask_english_tutor("test"))
    assert reply.ok is False and "band" in reply.html


def test_daily_limit_and_refund(monkeypatch) -> None:
    monkeypatch.setenv("AI_DAILY_LIMIT", "2")
    uid = 990001
    assert db.take_ai_question(uid) == (True, 1)
    assert db.take_ai_question(uid) == (True, 0)
    assert db.take_ai_question(uid) == (False, 0)
    db.refund_ai_question(uid)
    assert db.take_ai_question(uid)[0] is True
    # admins are not limited
    admin = db.get_bot_settings().admin_chat_ids[0]
    for _ in range(5):
        assert db.take_ai_question(admin)[0] is True


def test_ai_handlers_are_registered_before_catch_all() -> None:
    from app.bot import handlers

    names = [h.callback.__name__ for h in handlers.router.message.handlers]
    assert names.index("msg_ai_tutor") < names.index("msg_unhandled_text")
    assert names[-1] == "msg_unhandled_text"
