from __future__ import annotations

from fastapi import APIRouter, Query

from ..database import db_session

router = APIRouter(prefix="/api", tags=["search"])


@router.get("/search")
def search_platform(q: str = Query(default="", max_length=100)):
    query = q.strip()
    if not query:
        with db_session() as conn:
            courses = [dict(r) for r in conn.execute("SELECT id, title_uz, title_en, level FROM courses ORDER BY sort_order ASC LIMIT 5").fetchall()]
            units = [dict(r) for r in conn.execute("SELECT id, course_id, unit_number, title_uz, title_en FROM units ORDER BY id ASC LIMIT 6").fetchall()]
            mocks = [dict(r) for r in conn.execute("SELECT id, title_uz, title_en, level, duration_minutes FROM mock_exams ORDER BY id ASC LIMIT 4").fetchall()]
        return {"courses": courses, "units": units, "vocabulary": [], "mocks": mocks}

    like = f"%{query}%"
    with db_session() as conn:
        courses = [
            dict(r)
            for r in conn.execute(
                """
                SELECT id, title_uz, title_en, level FROM courses
                WHERE title_uz LIKE ? OR title_en LIKE ? OR subtitle_uz LIKE ? OR subtitle_en LIKE ?
                LIMIT 6
                """,
                (like, like, like, like),
            ).fetchall()
        ]
        units = [
            dict(r)
            for r in conn.execute(
                """
                SELECT id, course_id, unit_number, title_uz, title_en, grammar_title FROM units
                WHERE title_uz LIKE ? OR title_en LIKE ? OR grammar_title LIKE ? OR summary_uz LIKE ?
                LIMIT 8
                """,
                (like, like, like, like),
            ).fetchall()
        ]
        vocabulary = [
            dict(r)
            for r in conn.execute(
                """
                SELECT v.id, v.unit_id, v.word, v.ipa, v.translation_uz, v.part_of_speech
                FROM vocabulary v
                WHERE v.word LIKE ? OR v.translation_uz LIKE ? OR v.definition_en LIKE ?
                LIMIT 10
                """,
                (like, like, like),
            ).fetchall()
        ]
        mocks = [
            dict(r)
            for r in conn.execute(
                """
                SELECT id, title_uz, title_en, level, duration_minutes FROM mock_exams
                WHERE title_uz LIKE ? OR title_en LIKE ? OR description_uz LIKE ?
                LIMIT 6
                """,
                (like, like, like),
            ).fetchall()
        ]
    return {"courses": courses, "units": units, "vocabulary": vocabulary, "mocks": mocks}
