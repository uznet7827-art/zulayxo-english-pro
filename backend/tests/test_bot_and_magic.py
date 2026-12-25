from __future__ import annotations

import asyncio
import hashlib
import hmac
import json
import time
from urllib.parse import urlencode

from fastapi.testclient import TestClient

from app import config
from app.bot import db as bot_db
from app.bot import keyboards, pdf_gen, quiz_parser, vocab_service
from app.bot.config import get_bot_settings
from app.bot.seed_banks import seed_bot_banks
from app.main import app


def test_zulayxo_pro_original_curriculum_srs_errors_and_mp3(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "bot_test.db")
    monkeypatch.setattr(pdf_gen, "TMP_PDF_DIR", tmp_path / "pdfs")
    monkeypatch.setattr(quiz_parser, "TMP_TPL_DIR", tmp_path / "tpls")
    monkeypatch.setattr(vocab_service, "TMP_AUDIO_DIR", tmp_path / "audio")

    with TestClient(app):
        bot_db.init_bot_tables()
        seed_bot_banks()

        cats = bot_db.list_bot_categories()
        assert len(cats) == 5
        assert sum(c["q_count"] for c in cats) == 30000
        assert all("TKT" not in c["title"] for c in cats)

        assert len(bot_db.list_english_cards("all")) == 24
        assert len(bot_db.list_english_cards("idiom")) == 10
        assert len(bot_db.search_english_cards("bullet")) >= 1

        # Verify clean 6-button reply keyboard without TKT or excluded items
        kb_texts = [btn.text for row in keyboards.main_reply_keyboard("https://example.com/miniapp").keyboard for btn in row]
        assert len(kb_texts) == 6
        assert keyboards.AI_TUTOR_TEXT in kb_texts
        joined = " | ".join(kb_texts).lower()
        for forbidden in ("tkt", "attestatsiya", "saytga kirish", "obunam", "tariflar", "savol berish", "kanal"):
            assert forbidden not in joined

        bot_db.upsert_tg_user(5394928008, "Xoldarxojayev", "Ibrohim")

        # Interactive Card quiz flow: wrong -> Error Lab -> Smart Adaptive fixes it
        q1 = bot_db.get_bot_unit_questions(bot_db.list_category_units(cats[0]["id"])[0]["id"])[:2]
        sid = bot_db.create_inline_quiz_session(5394928008, "Phrasal Quiz", "bot", 1, q1)
        wrong_opt = (q1[0]["correct_index"] + 1) % len(q1[0]["options"])
        fb_wrong = bot_db.submit_inline_quiz_answer(sid, 5394928008, "Xoldarxojayev", "Ibrohim", 0, wrong_opt)
        assert fb_wrong and fb_wrong["is_correct"] is False
        assert bot_db.count_pending_errors(5394928008) == 1

        _smart_title, smart_qs = bot_db.get_smart_adaptive_questions(5394928008, limit=5)
        assert len(smart_qs) == 5
        assert smart_qs[0]["prompt"] == q1[0]["prompt"]

        sid2 = bot_db.create_inline_quiz_session(5394928008, "Resolve Errors", "errors", 0, [smart_qs[0]])
        fb_right = bot_db.submit_inline_quiz_answer(
            sid2, 5394928008, "Xoldarxojayev", "Ibrohim", 0, smart_qs[0]["correct_index"]
        )
        assert fb_right and fb_right["is_correct"] is True
        assert bot_db.count_pending_errors(5394928008) == 0

        # CEFR / IELTS band estimation check
        cefr, pct, band = bot_db.estimate_cefr_and_ielts(8, 10)
        assert "C1" in cefr and pct == 80 and band == "Band 7.5"

        # SRS vocab & live neural MP3
        vocab = bot_db.list_srs_vocabulary(5394928008)
        assert len(vocab) == 27
        r_srs = bot_db.record_srs_review(5394928008, vocab[0]["id"], remembered=True)
        assert r_srs["mastery_level"] == 1

        mp3 = asyncio.run(vocab_service.synthesize_pronunciation_mp3("resilient"))
        assert mp3 is not None and len(mp3) > 1000

        for kind in ("idioms_cards", "vocab", "collocations", "grammar"):
            p = pdf_gen.generate_study_pdf(kind)
            assert p.exists() and p.stat().st_size > 1500
        assert len(quiz_parser.parse_quiz_bytes("sample.docx", quiz_parser.build_docx_template().read_bytes())) == 3
        assert len(quiz_parser.parse_quiz_bytes("sample.xlsx", quiz_parser.build_xlsx_template().read_bytes())) == 2


def test_bot_magic_login_otp_and_webapp_hmac(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "magic_test.db")

    with TestClient(app) as client:
        bot_db.upsert_tg_user(5394928008, "Xoldarxojayev", "Ibrohim")
        code, magic_token, handle = bot_db.create_web_login_code(5394928008, "Xoldarxojayev", "Ibrohim")
        assert handle == "@xoldarxojayev"

        r1 = client.post("/api/auth/telegram/magic", json={"token": magic_token})
        assert r1.status_code == 200
        assert r1.json()["user"]["telegram_handle"] == "@xoldarxojayev"

        replay = client.post("/api/auth/telegram/magic", json={"token": magic_token})
        assert replay.status_code == 401

        r2 = client.post("/api/auth/telegram/verify", json={"telegram_handle": "@Xoldarxojayev", "code": code})
        assert r2.status_code == 200
        assert r2.json()["user"]["id"] == r1.json()["user"]["id"]

        bot_token = get_bot_settings().token
        if bot_token:
            user_json = json.dumps({"id": 5394928008, "username": "Xoldarxojayev", "first_name": "Ibrohim"})
            fields = {"auth_date": str(int(time.time())), "query_id": "test_q", "user": user_json}
            check_string = "\n".join(f"{k}={v}" for k, v in sorted(fields.items()))
            secret_key = hmac.new(b"WebAppData", bot_token.encode("utf-8"), hashlib.sha256).digest()
            fields["hash"] = hmac.new(secret_key, check_string.encode("utf-8"), hashlib.sha256).hexdigest()

            wa = client.post("/api/auth/telegram/webapp", json={"init_data": urlencode(fields)})
            assert wa.status_code == 200
            assert wa.json()["user"]["id"] == r1.json()["user"]["id"]

            bad_wa = client.post("/api/auth/telegram/webapp", json={"init_data": urlencode({**fields, "hash": "0" * 64})})
            assert bad_wa.status_code == 401


def test_render_ping_head_and_webhook_secret_guard(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "ping_test.db")
    with TestClient(app) as client:
        p_get = client.get("/ping")
        assert p_get.status_code == 200 and p_get.json()["awake"] is True

        p_head = client.head("/ping")
        assert p_head.status_code == 200

        h_head = client.head("/api/health")
        assert h_head.status_code == 200

        bad_wh = client.post(
            "/api/telegram/webhook",
            headers={"X-Telegram-Bot-Api-Secret-Token": "wrong-secret"},
            json={"update_id": 1},
        )
        assert bad_wh.status_code == 403



def test_miniapp_full_api_and_security(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "miniapp_test.db")
    with TestClient(app) as client:
        # 1. Invalid Telegram initData HMAC signature must fail cleanly with 401
        bad_init = client.get(
            "/api/miniapp/bootstrap",
            headers={"X-Telegram-Init-Data": "auth_date=1700000000&user=%7B%22id%22%3A1%7D&hash=deadbeef"},
        )
        assert bad_init.status_code == 401

        # 2. Local preview bootstrap returns seeded categories, SRS words, and profile
        boot = client.get("/api/miniapp/bootstrap")
        assert boot.status_code == 200
        payload = boot.json()
        assert len(payload["categories"]) == 5
        assert payload["stats"]["total_questions"] == 30000
        assert payload["stats"]["srs_total"] >= 20
        initial_xp = payload["profile"]["xp"]

        # 3. Start Smart Quiz -> wrong answer adds to Error Lab -> right answer clears it
        quiz = client.get("/api/miniapp/quiz?mode=daily10").json()
        assert len(quiz["questions"]) == 10
        q0 = quiz["questions"][0]
        wrong_choice = (q0["correct_index"] + 1) % len(q0["options"])

        ans_wrong = client.post(
            "/api/miniapp/quiz/answer",
            json={
                "prompt": q0["prompt"],
                "options": q0["options"],
                "correct_index": q0["correct_index"],
                "chosen_option": wrong_choice,
                "explanation": q0.get("explanation") or "",
                "topic_label": q0.get("topic_label") or "Grammar",
            },
        )
        assert ans_wrong.status_code == 200
        assert ans_wrong.json()["is_correct"] is False
        assert ans_wrong.json()["profile"]["pending_errors"] >= 1

        errs = client.get("/api/miniapp/errors").json()["items"]
        assert any(item["prompt"] == q0["prompt"] for item in errs)

        ans_right = client.post(
            "/api/miniapp/quiz/answer",
            json={
                "prompt": q0["prompt"],
                "options": q0["options"],
                "correct_index": q0["correct_index"],
                "chosen_option": q0["correct_index"],
                "explanation": q0.get("explanation") or "",
                "topic_label": q0.get("topic_label") or "Grammar",
            },
        )
        assert ans_right.status_code == 200
        assert ans_right.json()["is_correct"] is True
        assert ans_right.json()["profile"]["xp"] > initial_xp
        assert ans_right.json()["profile"]["pending_errors"] == 0

        # 4. Cards & SRS flashcard spaced-repetition review
        cards_res = client.get("/api/miniapp/cards?kind=idiom").json()
        assert len(cards_res["cards"]) >= 1
        word_id = cards_res["srs_words"][0]["id"]
        srs_res = client.post("/api/miniapp/srs/review", json={"word_id": word_id, "remembered": True})
        assert srs_res.status_code == 200
        assert srs_res.json()["review"]["mastery_level"] == 1
        assert srs_res.json()["profile"]["srs_mastered"] >= 1

        # 5. Pronounce MP3 streaming endpoint
        async def fake_tts(text: str, voice: str = "en-GB-SoniaNeural"):
            return b"ID3fake-mp3-data" * 40

        monkeypatch.setattr("app.routers.miniapp.synthesize_pronunciation_mp3", fake_tts)
        audio = client.get("/api/miniapp/pronounce?text=ubiquitous")
        assert audio.status_code == 200
        assert audio.headers["content-type"].startswith("audio/mpeg")
        assert len(audio.content) > 100

        # 6. Study PDF guide download
        pdf = client.get("/api/miniapp/pdf/idioms_cards")
        assert pdf.status_code == 200
        assert pdf.headers["content-type"].startswith("application/pdf")
        assert pdf.content.startswith(b"%PDF")

        # 7. Custom quiz text creation, fetch, and deletion
        created = client.post(
            "/api/miniapp/custom-quizzes/parse-text",
            json={
                "title": "MiniApp Test Quiz",
                "raw_text": "Seldom ___ such poise. | she has | has she* | did she has | had she got",
            },
        )
        assert created.status_code == 200
        cid = created.json()["quiz_id"]
        assert created.json()["question_count"] == 1

        custom_session = client.get(f"/api/miniapp/quiz?mode=custom&source_id={cid}")
        assert custom_session.status_code == 200
        assert len(custom_session.json()["questions"]) == 1

        deleted = client.delete(f"/api/miniapp/custom-quizzes/{cid}")
        assert deleted.status_code == 200
        assert deleted.json()["deleted"] is True
