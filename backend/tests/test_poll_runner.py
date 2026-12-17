"""Poll runs must stop when nobody answers, and every poll carries a stop button."""
from __future__ import annotations

import asyncio
from types import SimpleNamespace

from app.bot import db, handlers
from app.database import init_db


def setup_module(_module) -> None:
    init_db()
    db.init_bot_tables()


class FakeBot:
    def __init__(self) -> None:
        self.polls: list[dict] = []
        self.messages: list[str] = []
        self.stopped: list[int] = []
        self._id = 0

    def _next(self) -> int:
        self._id += 1
        return self._id

    async def send_message(self, chat_id, text, **kwargs):
        self.messages.append(text)
        return SimpleNamespace(message_id=self._next())

    async def send_poll(self, chat_id, **kwargs):
        mid = self._next()
        self.polls.append({"message_id": mid, **kwargs})
        return SimpleNamespace(message_id=mid, poll=SimpleNamespace(id=f"p{mid}"))

    async def stop_poll(self, chat_id, message_id, **kwargs):
        self.stopped.append(message_id)

    async def edit_message_reply_markup(self, **kwargs):
        return None


def _questions(n: int) -> list[dict]:
    return [
        {"prompt": f"Q{i}?", "options": ["a", "b", "c"], "correct_index": 0, "explanation": "", "topic_label": "T"}
        for i in range(n)
    ]


def test_unanswered_run_stops_after_two_polls(monkeypatch) -> None:
    monkeypatch.setattr(handlers, "POLL_WAIT_PRIVATE", 0.05)
    bot = FakeBot()
    asyncio.run(
        handlers._launch_poll_sequence(
            bot, 777, 777, "private", "Marathon", _questions(50), "bank", 0, "run:x", "menu:cats"
        )
    )
    assert len(bot.polls) == handlers.POLL_MAX_UNANSWERED  # not 50
    assert bot.stopped == [bot.polls[-1]["message_id"]]  # the open poll is closed
    assert "Javob bo‘lmagani uchun" in bot.messages[-1]
    # every poll has its own stop button
    assert all(p["reply_markup"].inline_keyboard[0][0].callback_data == "stop:777" for p in bot.polls)
    assert 777 not in handlers._ACTIVE_QUIZ_STOPS


def test_stop_command_helper_stops_a_running_poll(monkeypatch) -> None:
    monkeypatch.setattr(handlers, "POLL_WAIT_PRIVATE", 5)
    bot = FakeBot()

    async def scenario() -> None:
        task = asyncio.create_task(
            handlers._launch_poll_sequence(
                bot, 778, 778, "private", "Marathon", _questions(50), "bank", 0, "run:x", "menu:cats"
            )
        )
        await asyncio.sleep(0.05)
        assert handlers._stop_active_poll(778) is True
        await asyncio.wait_for(task, timeout=2)

    asyncio.run(scenario())
    assert len(bot.polls) == 1
    assert "Poll to‘xtatildi" in bot.messages[-1]
    assert handlers._stop_active_poll(778) is False
