"""3-day trial, subscription access, Top-5/Top-50 leaderboard, subscribe button."""
from __future__ import annotations

import asyncio
import hashlib
import hmac
import json
import time
from types import SimpleNamespace
from urllib.parse import urlencode

from fastapi.testclient import TestClient

from app.bot import db, handlers, keyboards
from app.database import init_db
from app.main import app

TOKEN = "123456:TEST_TOKEN"


def setup_module(_module) -> None:
    init_db()
    db.init_bot_tables()


def _user(tg_id: int, days_ago: float, vip: int = 0) -> dict:
    db.upsert_tg_user(tg_id, f"u{tg_id}", f"User{tg_id}")
    with db.db_session() as conn:
        conn.execute(
            "UPDATE tg_users SET joined_at = datetime('now', ?), vip_unlocked = ? WHERE tg_id = ?",
            (f"-{int(days_ago * 24 * 60)} minutes", vip, tg_id),
        )
    return db.get_tg_user(tg_id)


def test_access_levels() -> None:
    new = db.get_access(_user(610001, 0.5))
    assert new["trial_active"] and new["full_access"] and not new["premium"]
    assert new["trial_days_left"] == 3 and new["leaderboard_limit"] == 5

    expired = db.get_access(_user(610002, 3.2))
    assert not expired["trial_active"] and not expired["full_access"] and expired["leaderboard_limit"] == 5

    paid = db.get_access(_user(610003, 30, vip=1))
    assert paid["premium"] and paid["full_access"] and paid["leaderboard_limit"] == 50

    admin_id = db.get_bot_settings().admin_chat_ids[0]
    assert db.get_access(admin_id)["premium"]


def test_ai_limit_only_for_trial(monkeypatch) -> None:
    monkeypatch.setenv("AI_DAILY_LIMIT", "1")
    _user(610010, 1)
    assert db.take_ai_question(610010) == (True, 0)
    assert db.take_ai_question(610010)[0] is False
    _user(610011, 40, vip=1)
    for _ in range(5):
        assert db.take_ai_question(610011)[0] is True  # subscribers: no daily limit


class FakeMessage:
    def __init__(self, uid: int, text: str = "") -> None:
        self.from_user = SimpleNamespace(id=uid, username=f"u{uid}", first_name="T")
        self.chat = SimpleNamespace(id=uid)
        self.text = text
        self.sent: list[tuple[str, object]] = []
        self.bot = SimpleNamespace(send_chat_action=self._noop)

    async def _noop(self, *a, **k):
        return None

    async def answer(self, text, **kwargs):
        self.sent.append((text, kwargs.get("reply_markup")))


class FakeState:
    def __init__(self) -> None:
        self.state = None
        self.data: dict = {}

    async def clear(self):
        self.state, self.data = None, {}

    async def set_state(self, s):
        self.state = s

    async def get_data(self):
        return self.data

    async def update_data(self, **kw):
        self.data.update(kw)


def test_ai_is_closed_after_trial_with_subscribe_button() -> None:
    _user(610020, 5)
    msg, st = FakeMessage(610020, "🤖 AI Ustoz"), FakeState()
    asyncio.run(handlers.cmd_ai(msg, st))
    text, kb = msg.sent[-1]
    assert "sinov" in text.lower()
    assert kb.inline_keyboard[-1][0].callback_data == "vip:prices"
    assert st.state is None


def test_subscribe_button_and_menu() -> None:
    labels = [b.text for row in keyboards.main_reply_keyboard().keyboard for b in row]
    assert "👑 VIP olish" in labels and len(labels) <= 8
    _user(610030, 1)
    msg, st = FakeMessage(610030, "💎 Obuna olish"), FakeState()  # old label still works
    asyncio.run(handlers.msg_subscribe(msg, st))
    text, kb = msg.sent[-1]
    assert "Bepul sinov" in text and "kun qoldi" in text
    assert "49 000" in text and "199 000" in text
    one, full, talk = (row[0] for row in kb.inline_keyboard)
    assert one.url.startswith("https://t.me/Active_Copywriter?text=") and "610030" in one.url
    assert "199" in full.text and talk.url.startswith("https://t.me/Active_Copywriter")


def _init_data(tg_id: int) -> str:
    pairs = {"auth_date": str(int(time.time())), "user": json.dumps({"id": tg_id, "first_name": "M"})}
    check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    pairs["hash"] = hmac.new(secret, check.encode(), hashlib.sha256).hexdigest()
    return urlencode(pairs)


def test_miniapp_leaderboard_and_premium_units(monkeypatch) -> None:
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", TOKEN)
    monkeypatch.delenv("RENDER_EXTERNAL_URL", raising=False)
    monkeypatch.delenv("WEBHOOK_BASE_URL", raising=False)
    for i in range(12):
        _user(620000 + i, 10)
    _user(620100, 10)  # expired, no subscription
    _user(620101, 10, vip=1)  # subscriber
    with TestClient(app) as client:
        free = client.get("/api/miniapp/bootstrap", headers={"X-Telegram-Init-Data": _init_data(620100)}).json()
        paid = client.get("/api/miniapp/bootstrap", headers={"X-Telegram-Init-Data": _init_data(620101)}).json()
        assert len(free["leaderboard"]) == 5
        assert len(paid["leaderboard"]) > 5
        assert free["profile"]["access"]["full_access"] is False
        assert paid["profile"]["access"]["premium"] is True
        assert free["actor"]["subscribe_url"] == "https://t.me/Active_Copywriter"

        locked_unit = next(u for c in free["categories"] for u in c["units"] if not u["is_free"])
        q_free = client.get(f"/api/miniapp/quiz?mode=unit&source_id={locked_unit['id']}",
                            headers={"X-Telegram-Init-Data": _init_data(620100)}).json()
        q_paid = client.get(f"/api/miniapp/quiz?mode=unit&source_id={locked_unit['id']}",
                            headers={"X-Telegram-Init-Data": _init_data(620101)}).json()
        assert q_free["locked"] is True and q_free["questions"] == []
        assert q_paid["locked"] is False and q_paid["questions"]
