from __future__ import annotations

import json
from fastapi import APIRouter, Depends, HTTPException, status

from ..auth import require_admin
from ..database import db_session
from ..schemas import (
    CourseCreateRequest,
    QuestionCreateRequest,
    UnitCreateRequest,
    VocabularyCreateRequest,
)

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.get("/stats")
def get_admin_stats(_admin: dict = Depends(require_admin)):
    with db_session() as conn:
        users_count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        courses_count = conn.execute("SELECT COUNT(*) FROM courses").fetchone()[0]
        units_count = conn.execute("SELECT COUNT(*) FROM units").fetchone()[0]
        vocab_count = conn.execute("SELECT COUNT(*) FROM vocabulary").fetchone()[0]
        questions_count = conn.execute("SELECT COUNT(*) FROM questions").fetchone()[0]
        attempts_count = conn.execute("SELECT COUNT(*) FROM exam_attempts").fetchone()[0]
        avg_pct = conn.execute("SELECT COALESCE(ROUND(AVG(percentage), 1), 0) FROM exam_attempts").fetchone()[0]
        recent_attempts = [
            dict(r)
            for r in conn.execute(
                """
                SELECT a.id, u.full_name, u.username, m.title_uz, a.score, a.total, a.percentage, a.estimated_band, a.created_at
                FROM exam_attempts a
                JOIN users u ON u.id = a.user_id
                JOIN mock_exams m ON m.id = a.mock_id
                ORDER BY a.id DESC
                LIMIT 10
                """
            ).fetchall()
        ]
    return {
        "counts": {
            "users": users_count,
            "courses": courses_count,
            "units": units_count,
            "vocabulary": vocab_count,
            "questions": questions_count,
            "attempts": attempts_count,
            "avg_score_percent": avg_pct,
        },
        "recent_attempts": recent_attempts,
    }


@router.post("/courses", status_code=status.HTTP_201_CREATED)
def create_course(req: CourseCreateRequest, _admin: dict = Depends(require_admin)):
    with db_session() as conn:
        exists = conn.execute("SELECT id FROM courses WHERE slug = ?", (req.slug.strip(),)).fetchone()
        if exists:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Bu slug allaqachon mavjud")
        max_order = conn.execute("SELECT COALESCE(MAX(sort_order), 0) FROM courses").fetchone()[0]
        cid = conn.execute(
            """
            INSERT INTO courses (slug, title_uz, title_en, subtitle_uz, subtitle_en, level, badge, accent_color, sort_order)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                req.slug.strip(),
                req.title_uz.strip(),
                req.title_en.strip(),
                req.subtitle_uz.strip(),
                req.subtitle_en.strip(),
                req.level.strip(),
                req.badge.strip(),
                req.accent_color.strip(),
                max_order + 1,
            ),
        ).lastrowid
        row = dict(conn.execute("SELECT * FROM courses WHERE id = ?", (cid,)).fetchone())
    return {"course": row}


@router.delete("/courses/{course_id}")
def delete_course(course_id: int, _admin: dict = Depends(require_admin)):
    with db_session() as conn:
        res = conn.execute("DELETE FROM courses WHERE id = ?", (course_id,))
        if res.rowcount == 0:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Kurs topilmadi")
    return {"deleted": True, "id": course_id}


@router.post("/units", status_code=status.HTTP_201_CREATED)
def create_unit(req: UnitCreateRequest, _admin: dict = Depends(require_admin)):
    with db_session() as conn:
        course = conn.execute("SELECT id FROM courses WHERE id = ?", (req.course_id,)).fetchone()
        if not course:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Kurs topilmadi")
        uid = conn.execute(
            """
            INSERT INTO units (
                course_id, unit_number, title_uz, title_en, summary_uz, summary_en,
                grammar_title, grammar_markdown, common_mistake_uz, sort_order
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                req.course_id,
                req.unit_number,
                req.title_uz.strip(),
                req.title_en.strip(),
                req.summary_uz.strip(),
                req.summary_en.strip(),
                req.grammar_title.strip(),
                req.grammar_markdown.strip(),
                req.common_mistake_uz.strip(),
                req.unit_number,
            ),
        ).lastrowid
        row = dict(conn.execute("SELECT * FROM units WHERE id = ?", (uid,)).fetchone())
    return {"unit": row}


@router.delete("/units/{unit_id}")
def delete_unit(unit_id: int, _admin: dict = Depends(require_admin)):
    with db_session() as conn:
        res = conn.execute("DELETE FROM units WHERE id = ?", (unit_id,))
        if res.rowcount == 0:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Unit topilmadi")
    return {"deleted": True, "id": unit_id}


@router.post("/vocabulary", status_code=status.HTTP_201_CREATED)
def create_vocabulary(req: VocabularyCreateRequest, _admin: dict = Depends(require_admin)):
    with db_session() as conn:
        unit = conn.execute("SELECT id FROM units WHERE id = ?", (req.unit_id,)).fetchone()
        if not unit:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Unit topilmadi")
        vid = conn.execute(
            """
            INSERT INTO vocabulary (unit_id, word, ipa, part_of_speech, translation_uz, definition_en, example_en, example_uz)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                req.unit_id,
                req.word.strip(),
                req.ipa.strip(),
                req.part_of_speech.strip(),
                req.translation_uz.strip(),
                req.definition_en.strip(),
                req.example_en.strip(),
                req.example_uz.strip(),
            ),
        ).lastrowid
        row = dict(conn.execute("SELECT * FROM vocabulary WHERE id = ?", (vid,)).fetchone())
    return {"vocabulary": row}


@router.post("/questions", status_code=status.HTTP_201_CREATED)
def create_question(req: QuestionCreateRequest, _admin: dict = Depends(require_admin)):
    if req.unit_id is None and req.mock_id is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="unit_id yoki mock_id ko'rsatilishi shart")
    if req.correct_index >= len(req.options):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="correct_index variantlar sonidan kichik bo'lishi kerak")

    with db_session() as conn:
        qid = conn.execute(
            """
            INSERT INTO questions (
                unit_id, mock_id, passage_title, passage_text, prompt,
                options_json, correct_index, explanation_uz, explanation_en, topic_tag
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                req.unit_id,
                req.mock_id,
                req.passage_title,
                req.passage_text,
                req.prompt.strip(),
                json.dumps(req.options),
                req.correct_index,
                req.explanation_uz.strip(),
                req.explanation_en.strip(),
                req.topic_tag.strip(),
            ),
        ).lastrowid
        row = dict(conn.execute("SELECT * FROM questions WHERE id = ?", (qid,)).fetchone())
        row["options"] = json.loads(row.pop("options_json"))
    return {"question": row}
