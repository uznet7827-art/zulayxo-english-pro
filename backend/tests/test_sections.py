from app.bot import db
from app.database import db_session
from app.main import app
from fastapi.testclient import TestClient


def test_one_section_opens_only_that_section():
    with TestClient(app):
        db.upsert_tg_user(640001, "s", "S")
        with db_session() as conn:
            conn.execute("UPDATE tg_users SET joined_at = '2020-01-01 00:00:00' WHERE tg_id = 640001")
            unit = conn.execute("SELECT id, category_id FROM bot_units WHERE is_free = 0 LIMIT 1").fetchone()
            other = conn.execute(
                "SELECT category_id FROM bot_units WHERE is_free = 0 AND category_id != ? LIMIT 1", (unit[1],)
            ).fetchone()
        assert not db.can_open_category(640001, unit[1])
        assert db.set_category_access(640001, unit[1], True)
        assert db.can_open_category(640001, unit[1])
        if other:
            assert not db.can_open_category(640001, other[0])
        assert db.get_access(640001)["categories"] == [unit[1]]
        db.set_category_access(640001, unit[1], False)
        assert not db.can_open_category(640001, unit[1])
