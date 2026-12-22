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
from app.bot.zulayho_topics_pack import LEVEL_TOPICS_BY_SLUG
from app.main import app


def test_300_zulayho_topics_well_formed_and_seeded(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "topics_300.db")

    # Verify raw banks: 5 levels x 60 topics (30 grammar + 30 vocab) = 300 topics, 900 questions
    total_topics = 0
    all_prompts: set[str] = set()
    existing_prompts = {
        q[0] for c in GENERAL_ENGLISH_CURRICULUM for u in c["units"] for q in u["questions"]
    } | {q[0] for units in pro_units().values() for u in units for q in u["questions"]}

    for slug, items in LEVEL_TOPICS_BY_SLUG.items():
        assert len(items) == 60, slug
        g = [i for i in items if i["track"] == "grammar"]
        v = [i for i in items if i["track"] == "vocabulary"]
        assert [i["num"] for i in g] == list(range(1, 31)), slug
        assert [i["num"] for i in v] == list(range(1, 31)), slug
        for item in items:
            assert item["title"].strip() and len(item["rule_uz"].strip()) >= 20
            assert len(item["questions"]) == 3, item["title"]
            for raw_q in item["questions"]:
                prompt, options, idx, expl = build_question(raw_q)
                assert prompt not in existing_prompts, f"Duplicate with base: {prompt}"
                assert prompt not in all_prompts, f"Duplicate prompt: {prompt}"
                all_prompts.add(prompt)
                assert len(prompt) <= 290
                assert len(options) == 4 and len({o.strip().lower() for o in options}) == 4
                assert all(0 < len(o.strip()) <= 98 for o in options)
                assert 0 <= idx < 4 and expl.strip()
        total_topics += len(items)

    assert total_topics == 300
    assert len(all_prompts) == 900

    with TestClient(app):
        bot_db.init_bot_tables()
        seed_bot_banks()
        seed_bot_banks()  # idempotent check

        a1 = [c for c in bot_db.list_bot_categories() if c["slug"] == "elementary-a1"][0]
        units = bot_db.list_category_units(a1["id"])
        assert len(units) >= 63  # 3 base + pro + 30 grammar + 30 vocab

        # Track-filtered paginated inline keyboard keeps rows clean and compact
        kb_g = keyboards.units_keyboard(units, has_full_access=True, cat_id=a1["id"], track="grammar", page=0)
        flat = [btn.text for row in kb_g.inline_keyboard for btn in row]
        assert any("Grammar (30)" in t for t in flat)
        assert any("Vocab (30)" in t for t in flat)
        assert len(kb_g.inline_keyboard) <= 14  # track row + 10 items + nav + back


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
