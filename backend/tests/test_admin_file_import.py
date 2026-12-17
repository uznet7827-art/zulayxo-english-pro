import asyncio

from app.bot import admin_bot, db
from app.bot.quiz_parser import build_pdf_template
from app.database import db_session
from app.main import app  # noqa: F401  (initialises tables)
from fastapi.testclient import TestClient


def test_pdf_template_is_read_and_saved_as_new_lessons():
    with TestClient(app):
        raw = build_pdf_template().read_bytes()
        questions, by_ai = asyncio.run(admin_bot._read_questions("Mening testim.pdf", raw))
        assert len(questions) >= 3 and not by_ai
        cat = db.list_bot_categories()[0]
        many = (questions * 40)[:120]
        created = admin_bot.save_imported_questions(cat["id"], "Mening testim", many, is_free=False)
        assert [c["count"] for c in created] == [50, 50, 20]
        assert created[1]["title"] == "Mening testim (2-qism)"
        with db_session() as conn:
            row = conn.execute("SELECT is_free FROM bot_units WHERE id = ?", (created[0]["unit_id"],)).fetchone()
            assert row[0] == 0
            for c in created:
                conn.execute("DELETE FROM bot_questions WHERE unit_id = ?", (c["unit_id"],))
                conn.execute("DELETE FROM bot_units WHERE id = ?", (c["unit_id"],))


def test_title_from_filename():
    assert admin_bot._title_from_filename("IELTS_reading-set_3.pdf") == "IELTS reading set 3"
