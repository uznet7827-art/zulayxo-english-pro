"""Pro question pack (325+), the 50-question free tier and the daily pronunciation limit."""
from __future__ import annotations

import hashlib
import hmac
import json
import time
from urllib.parse import urlencode

from fastapi.testclient import TestClient

from app.bot import db, pro_pack
from app.bot.general_english_curriculum import GENERAL_ENGLISH_CURRICULUM
from app.bot.seed_banks import seed_bot_banks
from app.database import init_db
from app.main import app

TOKEN = "123456:TEST_TOKEN"


def setup_module(_module) -> None:
    init_db()
    db.init_bot_tables()
    seed_bot_banks()


def test_pack_content_is_well_formed() -> None:
    slugs = {c["slug"] for c in GENERAL_ENGLISH_CURRICULUM}
    units = pro_pack.pro_units()
    assert set(units) <= slugs  # every unit goes into an existing section
    prompts: list[str] = []
    for slug, unit_list in units.items():
        numbers = [u["unit_number"] for u in unit_list]
        assert len(numbers) == len(set(numbers)), slug
        for unit in unit_list:
            assert unit["rule_uz"].strip() and unit["title"].strip()
            assert len(unit["questions"]) == 5, unit["title"]
            for prompt, correct, wrong, explanation in unit["questions"]:
                options = [correct, *wrong]
                assert len(options) == 4, prompt
                assert len({o.strip().lower() for o in options}) == 4, prompt  # no duplicate options
                assert all(o.strip() for o in options) and explanation.strip()
                assert len(prompt) <= 290 and all(len(o) <= 98 for o in options)  # Telegram poll limits
                prompts.append(prompt)
    assert len(prompts) == len(set(prompts))  # no repeated questions
    base_prompts = {q[0] for c in GENERAL_ENGLISH_CURRICULUM for u in c["units"] for q in u["questions"]}
    assert not base_prompts & set(prompts)


def test_shuffle_keeps_the_right_answer() -> None:
    for units in pro_pack.pro_units().values():
        for unit in units:
            for raw in unit["questions"]:
                prompt, options, idx, _ = pro_pack.build_question(raw)
                assert options[idx] == raw[1]
                assert pro_pack.build_question(raw)[1] == options  # stable order


def test_bank_has_30000_questions_and_15_free_units() -> None:
    seed_bot_banks()  # running again must not duplicate anything
    with db.db_session() as conn:
        total = conn.execute("SELECT COUNT(*) FROM bot_questions").fetchone()[0]
        assert total == 30000
        free_units = conn.execute("SELECT COUNT(*) FROM bot_units WHERE is_free = 1").fetchone()[0]
        assert free_units == 15
        assert pro_pack.count_free_questions(conn) == 1500


def test_free_users_only_get_free_questions() -> None:
    with db.db_session() as conn:
        free_prompts = {
            r[0]
            for r in conn.execute(
                "SELECT q.prompt FROM bot_questions q JOIN bot_units u ON u.id = q.unit_id WHERE u.is_free = 1"
            )
        }
    for _ in range(3):
        assert {q["prompt"] for q in db.get_marathon_50_questions(free_only=True)} <= free_prompts
        assert {q["prompt"] for q in db.get_daily_10_questions(free_only=True)} <= free_prompts
    _label, smart = db.get_smart_adaptive_questions(990777, free_only=True)
    assert {q["prompt"] for q in smart} <= free_prompts
    # the full pool reaches beyond the free 50
    seen: set[str] = set()
    for _ in range(10):
        seen |= {q["prompt"] for q in db.get_marathon_50_questions(free_only=False)}
    assert seen - free_prompts


def _user(tg_id: int, days_ago: int, vip: int = 0) -> None:
    db.upsert_tg_user(tg_id, f"u{tg_id}", "T")
    with db.db_session() as conn:
        conn.execute(
            "UPDATE tg_users SET joined_at = datetime('now', ?), vip_unlocked = ? WHERE tg_id = ?",
            (f"-{days_ago} days", vip, tg_id),
        )


def test_pronunciation_limit(monkeypatch) -> None:
    monkeypatch.setenv("TTS_DAILY_LIMIT", "2")
    _user(640001, 1)  # trial user, not subscribed
    assert db.take_tts_play(640001) == (True, 1)
    assert db.take_tts_play(640001) == (True, 0)
    assert db.take_tts_play(640001)[0] is False
    db.refund_tts_play(640001)
    assert db.take_tts_play(640001)[0] is True
    _user(640002, 30, vip=1)  # Pro: unlimited
    for _ in range(10):
        assert db.take_tts_play(640002)[0] is True


def _init(uid: int) -> str:
    pairs = {"auth_date": str(int(time.time())), "user": json.dumps({"id": uid, "first_name": "T"})}
    check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret = hmac.new(b"WebAppData", TOKEN.encode(), hashlib.sha256).digest()
    pairs["hash"] = hmac.new(secret, check.encode(), hashlib.sha256).hexdigest()
    return urlencode(pairs)


def test_miniapp_pronounce_limit_and_free_quiz(monkeypatch) -> None:
    from app.routers import miniapp

    async def fake_tts(text: str) -> bytes:
        return b"ID3" + b"0" * 600

    monkeypatch.setattr(miniapp, "synthesize_pronunciation_mp3", fake_tts)
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", TOKEN)
    monkeypatch.setenv("TTS_DAILY_LIMIT", "1")
    monkeypatch.delenv("RENDER_EXTERNAL_URL", raising=False)
    monkeypatch.delenv("WEBHOOK_BASE_URL", raising=False)
    _user(640010, 10)  # expired trial, no subscription
    _user(640011, 10, vip=1)
    with TestClient(app) as client:
        h_free = {"X-Telegram-Init-Data": _init(640010)}
        h_pro = {"X-Telegram-Init-Data": _init(640011)}
        assert client.get("/api/miniapp/pronounce?text=apple", headers=h_free).status_code == 200
        limited = client.get("/api/miniapp/pronounce?text=apple", headers=h_free)
        assert limited.status_code == 429 and "60" not in limited.json()["detail"]
        for _ in range(3):
            assert client.get("/api/miniapp/pronounce?text=apple", headers=h_pro).status_code == 200

        with db.db_session() as conn:
            free_prompts = {
                r[0]
                for r in conn.execute(
                    "SELECT q.prompt FROM bot_questions q JOIN bot_units u ON u.id = q.unit_id WHERE u.is_free = 1"
                )
            }
        quiz = client.get("/api/miniapp/quiz?mode=marathon50", headers=h_free).json()
        assert len(quiz["questions"]) == 50
        assert {q["prompt"] for q in quiz["questions"]} <= free_prompts
        boot = client.get("/api/miniapp/bootstrap", headers=h_pro).json()
        assert boot["stats"]["total_questions"] >= 300
