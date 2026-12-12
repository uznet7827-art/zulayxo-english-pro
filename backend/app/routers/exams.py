from __future__ import annotations

import json
from fastapi import APIRouter, Depends, HTTPException, status

from ..auth import get_current_user, get_optional_user
from ..database import db_session
from ..schemas import MockSubmitRequest

router = APIRouter(prefix="/api", tags=["exams"])


def _estimate_band(percentage: float) -> str:
    if percentage >= 90:
        return "Band 8.5 (C2)"
    if percentage >= 80:
        return "Band 7.5 (C1)"
    if percentage >= 68:
        return "Band 6.5 (B2+)"
    if percentage >= 55:
        return "Band 6.0 (B2)"
    if percentage >= 40:
        return "Band 5.0 (B1)"
    return "Band 4.5 (A2-B1)"


@router.get("/mocks")
def list_mocks():
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT m.*,
                   (SELECT COUNT(*) FROM questions q WHERE q.mock_id = m.id) AS question_count
            FROM mock_exams m
            ORDER BY m.is_featured DESC, m.id ASC
            """
        ).fetchall()
    return {"mocks": [dict(r) for r in rows]}


@router.get("/mocks/{mock_id}")
def get_mock_detail(mock_id: int):
    with db_session() as conn:
        row = conn.execute("SELECT * FROM mock_exams WHERE id = ?", (mock_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Mock imtihon topilmadi")
        mock = dict(row)
        q_rows = conn.execute(
            "SELECT id, passage_title, passage_text, prompt, options_json, topic_tag FROM questions WHERE mock_id = ? ORDER BY id ASC",
            (mock_id,),
        ).fetchall()
        questions = []
        for q in q_rows:
            qd = dict(q)
            qd["options"] = json.loads(qd.pop("options_json"))
            questions.append(qd)
        mock["questions"] = questions
    return {"mock": mock}


@router.post("/mocks/{mock_id}/submit")
def submit_mock_exam(mock_id: int, req: MockSubmitRequest, user: dict | None = Depends(get_optional_user)):
    with db_session() as conn:
        mock_row = conn.execute("SELECT * FROM mock_exams WHERE id = ?", (mock_id,)).fetchone()
        if not mock_row:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Mock imtihon topilmadi")

        q_rows = conn.execute(
            "SELECT id, prompt, options_json, correct_index, explanation_uz, explanation_en, topic_tag FROM questions WHERE mock_id = ? ORDER BY id ASC",
            (mock_id,),
        ).fetchall()
        if not q_rows:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Mockda savollar mavjud emas")

        score = 0
        review = []
        for q in q_rows:
            qid = q["id"]
            selected = req.answers.get(qid)
            is_correct = selected is not None and int(selected) == int(q["correct_index"])
            if is_correct:
                score += 1
            review.append(
                {
                    "question_id": qid,
                    "prompt": q["prompt"],
                    "options": json.loads(q["options_json"]),
                    "selected_index": selected,
                    "correct_index": q["correct_index"],
                    "is_correct": is_correct,
                    "explanation_uz": q["explanation_uz"],
                    "explanation_en": q["explanation_en"],
                    "topic_tag": q["topic_tag"],
                }
            )

        total = len(q_rows)
        percentage = round((score / total) * 100, 1) if total else 0.0
        band = _estimate_band(percentage)

        attempt_id = None
        xp_earned = 0
        if user:
            attempt_id = conn.execute(
                """
                INSERT INTO exam_attempts (user_id, mock_id, score, total, percentage, estimated_band, duration_seconds, answers_json)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (user["id"], mock_id, score, total, percentage, band, req.duration_seconds, json.dumps(review)),
            ).lastrowid
            xp_earned = score * 20 + 30
            conn.execute("UPDATE users SET xp = xp + ? WHERE id = ?", (xp_earned, user["id"]))

    return {
        "attempt_id": attempt_id,
        "mock_id": mock_id,
        "mock_title_uz": mock_row["title_uz"],
        "mock_title_en": mock_row["title_en"],
        "score": score,
        "total": total,
        "percentage": percentage,
        "estimated_band": band,
        "duration_seconds": req.duration_seconds,
        "xp_earned": xp_earned,
        "saved": bool(user),
        "review": review,
    }


@router.get("/attempts")
def list_my_attempts(user: dict = Depends(get_current_user)):
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT a.id, a.mock_id, m.title_uz, m.title_en, m.level,
                   a.score, a.total, a.percentage, a.estimated_band, a.duration_seconds, a.created_at
            FROM exam_attempts a
            JOIN mock_exams m ON m.id = a.mock_id
            WHERE a.user_id = ?
            ORDER BY a.id DESC
            LIMIT 25
            """,
            (user["id"],),
        ).fetchall()
        mastered_words = conn.execute(
            "SELECT COUNT(*) FROM user_word_mastery WHERE user_id = ? AND status = 'mastered'",
            (user["id"],),
        ).fetchone()[0]
        completed_units = conn.execute(
            "SELECT COUNT(*) FROM user_unit_progress WHERE user_id = ? AND completed = 1",
            (user["id"],),
        ).fetchone()[0]
    return {
        "attempts": [dict(r) for r in rows],
        "stats": {
            "mastered_words": mastered_words,
            "completed_units": completed_units,
            "total_attempts": len(rows),
        },
    }
