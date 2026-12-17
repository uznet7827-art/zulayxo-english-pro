"""Mini App must grade answers itself and keep custom quizzes private."""
from __future__ import annotations

import hashlib
import hmac
import json
import time
from urllib.parse import urlencode

from fastapi.testclient import TestClient

from app.bot import db
from app.main import app

TOKEN = "123456:TEST_TOKEN"


def _init_data(tg_id: int, first_name: str) -> str:
    pairs = {
        "auth_date": str(int(time.time())),
        "user": json.dumps({"id": tg_id, "first_name": first_name}),
    }
    check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    pairs["hash"] = hmac.new(secret, check.encode(), hashlib.sha256).hexdigest()
    return urlencode(pairs)


def _client(monkeypatch) -> TestClient:
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", TOKEN)
    monkeypatch.delenv("RENDER_EXTERNAL_URL", raising=False)
    monkeypatch.delenv("WEBHOOK_BASE_URL", raising=False)
    return TestClient(app)


def test_client_cannot_fake_the_correct_answer(monkeypatch) -> None:
    with _client(monkeypatch) as client:
        hdr = {"X-Telegram-Init-Data": _init_data(888001, "Cheater")}
        quiz = client.get("/api/miniapp/quiz?mode=daily10", headers=hdr).json()
        q = quiz["questions"][0]
        wrong = (q["correct_index"] + 1) % len(q["options"])
        # Claim the wrong option is the right one, as a cheater would
        res = client.post(
            "/api/miniapp/quiz/answer",
            headers=hdr,
            json={"prompt": q["prompt"], "options": q["options"], "correct_index": wrong, "chosen_option": wrong},
        ).json()
        assert res["is_correct"] is False
        assert res["correct_index"] == q["correct_index"]

        made_up = client.post(
            "/api/miniapp/quiz/answer",
            headers=hdr,
            json={"prompt": "Invented question?", "options": ["a", "b"], "correct_index": 0, "chosen_option": 0},
        )
        assert made_up.status_code == 400


def test_custom_quiz_is_private(monkeypatch) -> None:
    with _client(monkeypatch) as client:
        owner = {"X-Telegram-Init-Data": _init_data(888002, "Owner")}
        other = {"X-Telegram-Init-Data": _init_data(888003, "Other")}
        created = client.post(
            "/api/miniapp/custom-quizzes/parse-text",
            headers=owner,
            json={"title": "Mine", "raw_text": "Capital of UK? | Paris | London* | Rome | Oslo"},
        ).json()
        qid = created["quiz_id"]
        assert client.get(f"/api/miniapp/quiz?mode=custom&source_id={qid}", headers=owner).status_code == 200
        assert client.get(f"/api/miniapp/quiz?mode=custom&source_id={qid}", headers=other).status_code == 404

        # the owner's own custom question is graded from the server's copy
        res = client.post(
            "/api/miniapp/quiz/answer",
            headers=owner,
            json={"prompt": "Capital of UK?", "options": ["Paris", "London", "Rome", "Oslo"],
                  "correct_index": 0, "chosen_option": 1},
        ).json()
        assert res["is_correct"] is True


def test_one_reminder_per_idle_stretch(monkeypatch) -> None:
    with _client(monkeypatch):
        db.upsert_tg_user(888004, "idle", "Idle")
        with db.db_session() as conn:
            conn.execute(
                "UPDATE tg_users SET last_active_at = datetime('now', '-4 hours'), last_nudge_at = 0 WHERE tg_id = 888004"
            )
        ids = [u["tg_id"] for u in db.list_inactive_users_for_nudge(idle_minutes=180, cooldown_hours=3)]
        assert 888004 in ids
        db.mark_user_nudged(888004)
        # 3+ hours later, still idle: no second reminder
        with db.db_session() as conn:
            conn.execute("UPDATE tg_users SET last_nudge_at = last_nudge_at - 4 * 3600 WHERE tg_id = 888004")
            conn.execute("UPDATE tg_users SET last_active_at = datetime('now', '-8 hours') WHERE tg_id = 888004")
        ids = [u["tg_id"] for u in db.list_inactive_users_for_nudge(idle_minutes=180, cooldown_hours=3)]
        assert 888004 not in ids


def test_same_prompt_uses_the_matching_options(monkeypatch) -> None:
    with db.db_session() as conn:
        unit = conn.execute("SELECT id FROM bot_units LIMIT 1").fetchone()[0]
        for opts, idx in ((["red", "blue"], 0), (["cat", "dog"], 1)):
            conn.execute(
                "INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation) VALUES (?, ?, ?, ?, '')",
                (unit, "Twin prompt?", json.dumps(opts), idx),
            )
    assert db.resolve_answer_key(1, "Twin prompt?", ["cat", "dog"])["correct_index"] == 1
    assert db.resolve_answer_key(1, "Twin prompt?", ["red", "blue"])["correct_index"] == 0
    with db.db_session() as conn:
        conn.execute("DELETE FROM bot_questions WHERE prompt = 'Twin prompt?'")
