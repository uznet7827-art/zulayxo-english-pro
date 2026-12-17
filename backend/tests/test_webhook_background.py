"""The webhook must answer Telegram at once and run the handler in the background."""
from __future__ import annotations

import asyncio

from fastapi.testclient import TestClient

from app import main


def test_webhook_returns_before_slow_handler_finishes(monkeypatch) -> None:
    monkeypatch.delenv("RENDER_EXTERNAL_URL", raising=False)
    monkeypatch.delenv("WEBHOOK_BASE_URL", raising=False)
    done: list[int] = []

    class SlowDispatcher:
        async def feed_update(self, bot, update) -> None:
            await asyncio.sleep(0.3)
            done.append(update.update_id)

    with TestClient(main.app) as client:
        main.app.state.bot = object()
        main.app.state.dp = SlowDispatcher()
        secret = main.get_bot_settings().webhook_secret
        res = client.post(
            "/api/telegram/webhook",
            json={"update_id": 7},
            headers={"X-Telegram-Bot-Api-Secret-Token": secret},
        )
        assert res.status_code == 200
        assert done == []  # answered before the handler finished
        main.app.state.bot = None
        main.app.state.dp = None
    # shutdown waits for background work
    assert done == [7]
