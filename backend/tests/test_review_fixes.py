"""Tests for the fixes found while reviewing the live bot (Dec 2026)."""
from __future__ import annotations

import asyncio

import httpx

from app.bot import db, keyboards, vocab_service
from app.database import init_db


def setup_module(_module) -> None:
    init_db()
    db.init_bot_tables()


def test_level_estimate_needs_enough_answers() -> None:
    # 1/1 used to report "C2 · Mastery · Band 8.5"
    assert db.estimate_cefr_and_ielts(1, 1) == ("Hali aniqlanmagan", 100, "—")
    assert db.estimate_cefr_and_ielts(1, 2)[0] == "Hali aniqlanmagan"
    assert db.estimate_cefr_and_ielts(0, 0) == ("Hali aniqlanmagan", 0, "—")
    cefr, pct, band = db.estimate_cefr_and_ielts(19, 20)
    assert cefr.startswith("C2") and pct == 95 and band == "Band 8.5"
    assert db.estimate_cefr_and_ielts(4, 10)[0].startswith("B1")


def test_reply_keyboard_does_not_open_miniapp_without_identity() -> None:
    kb = keyboards.main_reply_keyboard("https://example.com/miniapp")
    buttons = [b for row in kb.keyboard for b in row]
    assert any(b.text == keyboards.MINIAPP_REPLY_TEXT for b in buttons)
    assert all(b.web_app is None for b in buttons)
    inline = keyboards.miniapp_open_keyboard("https://example.com/miniapp")
    assert inline.inline_keyboard[0][0].web_app.url == "https://example.com/miniapp"


def test_lock_icon_only_when_user_cannot_open_unit() -> None:
    units = [
        {"id": 1, "unit_number": 1, "q_count": 5, "is_free": 1},
        {"id": 2, "unit_number": 2, "q_count": 5, "is_free": 0},
    ]
    locked = [b.text for row in keyboards.units_keyboard(units).inline_keyboard for b in row]
    assert any(t.startswith("🔒 Unit 2") for t in locked)
    opened = [
        b.text for row in keyboards.units_keyboard(units, has_full_access=True).inline_keyboard for b in row
    ]
    assert not any("🔒" in t for t in opened)


def test_guest_account_is_not_ranked() -> None:
    db.upsert_tg_user(db.GUEST_TG_ID, "guest", "Mehmon O'quvchi")
    db.upsert_tg_user(777000111, "real", "Real Learner")
    board_ids = [row["tg_id"] for row in db.get_leaderboard(50)]
    assert db.GUEST_TG_ID not in board_ids
    assert 777000111 in board_ids
    _user, _pos, total = db.get_user_rank_and_stats(777000111)
    with db.db_session() as conn:
        all_rows = conn.execute("SELECT COUNT(*) FROM tg_users").fetchone()[0]
    assert total == all_rows - 1


def test_word_lookup_falls_back_to_base_word(monkeypatch) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/thorough"):
            return httpx.Response(
                200,
                json=[{
                    "word": "thorough",
                    "phonetic": "/ˈθʌɹə/",
                    "meanings": [{"partOfSpeech": "adjective", "definitions": [{"definition": "Detailed."}]}],
                }],
            )
        return httpx.Response(404, json={"title": "No Definitions Found"})

    real_client = httpx.AsyncClient

    def fake_client(*args, **kwargs):
        kwargs["transport"] = httpx.MockTransport(handler)
        return real_client(*args, **kwargs)

    monkeypatch.setattr(vocab_service.httpx, "AsyncClient", fake_client)
    info = asyncio.run(vocab_service.lookup_word_with_audio("thoroughly"))
    assert info["found"] is True
    assert info["word"] == "thoroughly"
    assert info["base_word"] == "thorough"
    assert info["ipa"] == "/ˈθʌɹə/"

    missing = asyncio.run(vocab_service.lookup_word_with_audio("zzzqqq"))
    assert missing["found"] is False


def test_unhandled_text_handler_is_registered_last() -> None:
    from app.bot import handlers

    names = [h.callback.__name__ for h in handlers.router.message.handlers]
    assert names[-1] == "msg_unhandled_text"
    assert "msg_open_miniapp" in names


def test_app_page_is_not_cached_between_deploys() -> None:
    from fastapi.testclient import TestClient

    from app.config import FRONTEND_DIST_DIR
    from app.main import app

    if not (FRONTEND_DIST_DIR / "index.html").exists():
        return  # frontend not built in this environment
    with TestClient(app) as client:
        res = client.get("/miniapp")
        assert res.status_code == 200
        assert "no-cache" in res.headers.get("cache-control", "")
