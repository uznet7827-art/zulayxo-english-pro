"""Tests for Dec 18 & Dec 22 Zulayho requests:
- 300 Grammar & Vocabulary topics across A1-C1 (60/level, 900 well-formed questions)
- Topic PDF certificate generation + Mini App download endpoint
- Streamlined non-cluttered menus & track-paginated unit keyboards
- Admin Studio auto-create topic rule + quiz endpoint
"""
from __future__ import annotations

import asyncio

from fastapi.testclient import TestClient

from app import config
from app.bot import db as bot_db
from app.bot import keyboards, pdf_gen
from app.bot.general_english_curriculum import GENERAL_ENGLISH_CURRICULUM
from app.bot.pro_pack import build_question, pro_units
from app.bot.seed_banks import seed_bot_banks
from app.bot.zulayho_topics_pack import LEVEL_TOPICS_BY_SLUG, expanded_level_topics
from app.main import app


def test_300_zulayho_topics_well_formed_and_seeded(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "topics_300.db")

    # Verify full expanded banks: 5 levels x 60 topics x 100 unique questions = 30,000 questions
    expanded = expanded_level_topics()
    assert len(expanded) == 5
    total_topics = 0
    total_expanded_qs = 0
    total_free_units = 0

    for slug, items in expanded.items():
        assert len(items) == 60, slug
        g = [i for i in items if i["track"] == "grammar"]
        v = [i for i in items if i["track"] == "vocabulary"]
        assert [i["num"] for i in g] == list(range(1, 31)), slug
        assert [i["num"] for i in v] == list(range(1, 31)), slug
        free_in_level = sum(1 for i in items if i["is_free"])
        assert free_in_level == 3, slug
        total_free_units += free_in_level

        for item in items:
            assert item["title"].strip() and len(item["rule_uz"].strip()) >= 20
            assert len(item["questions"]) == 100, item["title"]
            topic_prompts: set[str] = set()
            for raw_q in item["questions"]:
                prompt, options, idx, expl = build_question(raw_q)
                assert prompt not in topic_prompts, f"Duplicate prompt inside {item['title']}: {prompt}"
                topic_prompts.add(prompt)
                assert len(prompt) <= 290
                assert len(options) == 4 and len({o.strip().lower() for o in options}) == 4
                assert all(0 < len(o.strip()) <= 98 for o in options)
                assert 0 <= idx < 4 and expl.strip()
            total_expanded_qs += len(item["questions"])
        total_topics += len(items)

    assert total_topics == 300
    assert total_expanded_qs == 30000
    assert total_free_units == 15

    with TestClient(app):
        bot_db.init_bot_tables()
        seed_bot_banks()
        seed_bot_banks()  # idempotent check

        cats = bot_db.list_bot_categories()
        assert len(cats) == 5  # clean A1-C1 only, no listening-lab / Asosiy clutter
        a1 = [c for c in cats if c["slug"] == "elementary-a1"][0]
        units = bot_db.list_category_units(a1["id"])
        assert len(units) == 60  # 30 grammar + 30 vocab cleanly
        assert sum(1 for u in units if u["is_free"]) == 3
        assert all(u["q_count"] == 100 for u in units)

        # Track-filtered paginated inline keyboard keeps rows clean and removes Asosiy tab
        kb_g = keyboards.units_keyboard(units, has_full_access=True, cat_id=a1["id"], track="grammar", page=0)
        flat = [btn.text for row in kb_g.inline_keyboard for btn in row]
        assert any("Grammar (30)" in t for t in flat)
        assert any("Vocab (30)" in t for t in flat)
        assert not any("Asosiy" in t for t in flat)
        assert len(kb_g.inline_keyboard) <= 14  # track row + 10 items + nav + back

        # 10-question milestone bonus mini-game trigger in inline feedback keyboard
        kb_10 = keyboards.inline_feedback_keyboard("sess1", 10, True, 100, bonus_milestone=10)
        flat_10 = [btn.text for row in kb_10.inline_keyboard for btn in row]
        assert any("Bonus O'yin" in t for t in flat_10)


def test_streamlined_menus_and_certificates(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "certs.db")
    monkeypatch.setattr(pdf_gen, "TMP_PDF_DIR", tmp_path / "pdfs")

    # Welcome inline menu stays focused (no 7-8 button clutter)
    wkb = keyboards.welcome_inline_keyboard("https://example.com/miniapp", "https://t.me/Active_Copywriter")
    w_buttons = [b for row in wkb.inline_keyboard for b in row]
    assert len(w_buttons) == 4

    # VIP DM button points directly to Zulayho's link
    vkb = keyboards.vip_prices_keyboard("https://t.me/Active_Copywriter", 42, "49 000", "199 000")
    assert vkb.inline_keyboard[2][0].url.startswith("https://t.me/Active_Copywriter")

    # Topic certificate PDF builds cleanly and endpoint returns application/pdf
    with TestClient(app) as client:
        bot_db.init_bot_tables()
        seed_bot_banks()
        pdf_path = pdf_gen.generate_topic_certificate_pdf(
            student_name="Zulayho Student",
            topic_title="A1 Grammar · 3. Verb To Be",
            score=3,
            total=3,
            tg_id=12345,
            cefr_label="B1 Intermediate",
        )
        assert pdf_path.exists()
        raw = pdf_path.read_bytes()
        assert raw.startswith(b"%PDF") and len(raw) > 2000

        resp = client.get("/api/miniapp/certificate?title=Verb+To+Be&score=3&total=3")
        assert resp.status_code == 200
        assert resp.headers["content-type"].startswith("application/pdf")
        assert resp.content.startswith(b"%PDF")


def test_admin_auto_create_topics_offline_and_curated(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "auto_topics.db")
    monkeypatch.setenv("ALLOW_ADMIN_PREVIEW", "1")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    with TestClient(app) as client:
        bot_db.init_bot_tables()
        seed_bot_banks()
        # Create a clean custom empty category to test pasting Zulayho's topic list
        c_res = client.post(
            "/api/admin-app/categories",
            json={"title": "Yangi Bo'lim", "description": "Sinov"},
        )
        assert c_res.status_code == 200
        cat_id = c_res.json()["id"]

        res = client.post(
            "/api/admin-app/topics/auto-create",
            json={
                "category_id": cat_id,
                "track": "grammar",
                "topics_text": "1. Present Simple\n2. Custom Unknown Idioms Topic",
                "is_free": 1,
                "questions_per_topic": 3,
            },
        )
        assert res.status_code == 200
        data = res.json()
        assert data["created_units"] == 2
        assert data["created_questions"] == 3  # 3 from curated Present Simple, template rule for custom
        units = bot_db.list_category_units(cat_id)
        assert len(units) == 2
        assert all(u["rule_uz"].strip() for u in units)

        # Mini App 10-question bonus XP endpoint is idempotent per milestone_key
        xp_before = client.get("/api/miniapp/bootstrap").json()["profile"]["xp"]
        r_bonus1 = client.post("/api/miniapp/bonus-xp", json={"amount": 25, "milestone_key": "ma:test:10"})
        assert r_bonus1.status_code == 200
        assert r_bonus1.json()["awarded"] is True
        assert r_bonus1.json()["xp_gain"] == 25
        assert r_bonus1.json()["profile"]["xp"] == xp_before + 25

        r_bonus2 = client.post("/api/miniapp/bonus-xp", json={"amount": 25, "milestone_key": "ma:test:10"})
        assert r_bonus2.status_code == 200
        assert r_bonus2.json()["awarded"] is False
        assert r_bonus2.json()["xp_gain"] == 0
