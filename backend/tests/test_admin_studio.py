"""Admin Studio: full editing of lessons, questions, vocabulary and bot texts."""
from __future__ import annotations

import asyncio

from fastapi.testclient import TestClient

from app.bot import keyboards, texts
from app.main import app

A = "/api/admin-app"


def _client(monkeypatch) -> TestClient:
    monkeypatch.delenv("RENDER_EXTERNAL_URL", raising=False)
    monkeypatch.delenv("WEBHOOK_BASE_URL", raising=False)
    return TestClient(app)


def test_admin_api_needs_admin(monkeypatch) -> None:
    with _client(monkeypatch) as client:
        # a request from outside (forwarded) without Telegram admin data is refused
        res = client.get(f"{A}/texts", headers={"X-Forwarded-For": "1.2.3.4"})
        assert res.status_code == 401


def test_edit_and_delete_lessons_and_questions(monkeypatch) -> None:
    with _client(monkeypatch) as client:
        cat_id = client.post(f"{A}/categories", json={"title": "Test bo'lim", "description": "d"}).json()["id"]
        assert client.put(f"{A}/categories/{cat_id}", json={"title": "Yangi nom", "description": "x"}).status_code == 200
        unit_id = client.post(f"{A}/units", json={"category_id": cat_id, "unit_number": 1, "title": "Unit A"}).json()["id"]
        assert client.put(f"{A}/units/{unit_id}", json={"title": "Unit B", "is_free": 0, "rule_uz": "r", "unit_number": 3}).status_code == 200

        bad = client.post(f"{A}/questions", json={"unit_id": unit_id, "prompt": "Que?", "options": ["a", "a"], "correct_index": 0})
        assert bad.status_code == 400
        out_of_range = client.post(f"{A}/questions", json={"unit_id": unit_id, "prompt": "Que?", "options": ["a", "b"], "correct_index": 3})
        assert out_of_range.status_code == 400

        qid = client.post(f"{A}/questions", json={"unit_id": unit_id, "prompt": "Pick one?", "options": ["a", "b", "c"], "correct_index": 1}).json()["id"]
        assert client.put(f"{A}/questions/{qid}", json={"prompt": "Pick two?", "options": ["x", "y"], "correct_index": 0, "explanation": "e"}).status_code == 200
        qs = client.get(f"{A}/units/{unit_id}/questions").json()["questions"]
        assert qs == [{"id": qid, "prompt": "Pick two?", "options": ["x", "y"], "correct_index": 0, "explanation": "e"}]

        assert client.delete(f"{A}/questions/{qid}").status_code == 200
        assert client.get(f"{A}/units/{unit_id}/questions").json()["questions"] == []

        ov = client.get(f"{A}/overview").json()
        ids = [c["id"] for c in ov["categories"]]
        assert client.post(f"{A}/categories/{cat_id}/move", json={"direction": "up"}).status_code == 200
        ids_after = [c["id"] for c in client.get(f"{A}/overview").json()["categories"]]
        assert ids_after.index(cat_id) == max(0, ids.index(cat_id) - 1)

        assert client.delete(f"{A}/units/{unit_id}").status_code == 200
        assert client.delete(f"{A}/categories/{cat_id}").status_code == 200
        assert cat_id not in [c["id"] for c in client.get(f"{A}/overview").json()["categories"]]


def test_cards_and_vocab_crud(monkeypatch) -> None:
    with _client(monkeypatch) as client:
        card = {"kind": "idiom", "term_en": "break the ice", "short_uz": "muzni eritmoq", "explanation_uz": "tanishuvni boshlash"}
        cid = client.post(f"{A}/cards", json=card).json()["id"]
        card["short_uz"] = "suhbatni boshlamoq"
        assert client.put(f"{A}/cards/{cid}", json=card).status_code == 200
        found = [c for c in client.get(f"{A}/cards").json()["cards"] if c["id"] == cid]
        assert found[0]["short_uz"] == "suhbatni boshlamoq"
        assert client.delete(f"{A}/cards/{cid}").status_code == 200

        data = client.get(f"{A}/vocab").json()
        topic = data["topics"][0]["id"]
        word = {"unit_id": topic, "word": "apple", "translation_uz": "olma", "definition_en": "a fruit",
                "example_en": "I eat an apple.", "example_uz": "Men olma yeyman."}
        wid = client.post(f"{A}/vocab", json=word).json()["id"]
        word["translation_uz"] = "olma (meva)"
        assert client.put(f"{A}/vocab/{wid}", json=word).status_code == 200
        assert any(w["id"] == wid and w["translation_uz"] == "olma (meva)" for w in client.get(f"{A}/vocab").json()["words"])
        assert client.delete(f"{A}/vocab/{wid}").status_code == 200
        assert client.post(f"{A}/vocab", json={**word, "unit_id": 999999}).status_code == 400


def test_texts_and_buttons_change_live(monkeypatch) -> None:
    with _client(monkeypatch) as client:
        listing = {t["key"]: t for t in client.get(f"{A}/texts").json()["texts"]}
        assert "welcome" in listing and "btn_ai" in listing

        # unknown placeholder and duplicate menu label are refused
        assert client.put(f"{A}/texts/welcome", json={"value": "Salom {nobody}"}).status_code == 400
        dup = listing["btn_smart"]["value"]
        assert client.put(f"{A}/texts/btn_ai", json={"value": dup}).status_code == 400

        assert client.put(f"{A}/texts/welcome", json={"value": "Salom **{name}** <b>x</b>"}).status_code == 200
        html_out = texts.html_text("welcome", name="Ali & Vali", brand="B", streak=1, xp=1, badge="b")
        assert html_out == "Salom <b>Ali &amp; Vali</b> &lt;b&gt;x&lt;/b&gt;"

        assert client.put(f"{A}/texts/btn_ai", json={"value": "🤖 Ustozga savol"}).status_code == 200
        labels = [b.text for row in keyboards.main_reply_keyboard().keyboard for b in row]
        assert "🤖 Ustozga savol" in labels

        # old and new labels both still open AI mode
        flt = texts.MenuButton("btn_ai")

        class Msg:
            def __init__(self, text: str) -> None:
                self.text = text

        assert asyncio.run(flt(Msg("🤖 Ustozga savol"))) is True
        assert asyncio.run(flt(Msg(texts.DEFS["btn_ai"].default))) is True
        assert asyncio.run(flt(Msg("boshqa"))) is False

        # reset brings back the default
        assert client.delete(f"{A}/texts/btn_ai").status_code == 200
        assert client.delete(f"{A}/texts/welcome").status_code == 200
        assert texts.get("btn_ai") == texts.DEFS["btn_ai"].default
        assert texts.get("welcome") == texts.DEFS["welcome"].default


def test_nudge_variants_split_on_dashes() -> None:
    parts = texts.variants("nudges")
    assert len(parts) == 4 and all("{name}" in p for p in parts)


def test_admin_panel_accepts_either_bot_and_rejects_non_admins(monkeypatch) -> None:
    import hashlib
    import hmac
    import json
    import time
    from urllib.parse import urlencode

    def init_data(token: str, uid: int) -> str:
        pairs = {"auth_date": str(int(time.time())), "user": json.dumps({"id": uid, "first_name": "A"})}
        check = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
        secret = hmac.new(b"WebAppData", token.encode(), hashlib.sha256).digest()
        pairs["hash"] = hmac.new(secret, check.encode(), hashlib.sha256).hexdigest()
        return urlencode(pairs)

    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "111:MAIN")
    monkeypatch.setenv("ADMIN_BOT_TOKEN", "222:ADMIN")
    admin_id = 5394928008
    with _client(monkeypatch) as client:
        fwd = {"X-Forwarded-For": "1.2.3.4"}
        for token in ("222:ADMIN", "111:MAIN"):
            res = client.get(f"{A}/texts", headers={**fwd, "X-Telegram-Init-Data": init_data(token, admin_id)})
            assert res.status_code == 200, token
        forged = client.get(f"{A}/texts", headers={**fwd, "X-Telegram-Init-Data": init_data("999:OTHER", admin_id)})
        assert forged.status_code == 401
        stranger = client.get(f"{A}/texts", headers={**fwd, "X-Telegram-Init-Data": init_data("111:MAIN", 42)})
        assert stranger.status_code == 403
