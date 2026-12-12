from __future__ import annotations

import json
from fastapi import APIRouter, Depends, HTTPException, status

from ..auth import get_current_user, get_optional_user
from ..database import db_session
from ..schemas import UnitQuizSubmitRequest, WordMasteryRequest

router = APIRouter(prefix="/api", tags=["courses"])


@router.get("/courses")
def list_courses(user: dict | None = Depends(get_optional_user)):
    with db_session() as conn:
        course_rows = conn.execute(
            "SELECT * FROM courses ORDER BY sort_order ASC, id ASC"
        ).fetchall()

        progress_map: dict[int, dict] = {}
        if user:
            prog_rows = conn.execute(
                "SELECT unit_id, completed, quiz_score, quiz_total FROM user_unit_progress WHERE user_id = ?",
                (user["id"],),
            ).fetchall()
            progress_map = {r["unit_id"]: dict(r) for r in prog_rows}

        result = []
        for c in course_rows:
            course = dict(c)
            unit_rows = conn.execute(
                """
                SELECT u.id, u.course_id, u.unit_number, u.title_uz, u.title_en,
                       u.summary_uz, u.summary_en, u.grammar_title,
                       (SELECT COUNT(*) FROM vocabulary v WHERE v.unit_id = u.id) AS word_count,
                       (SELECT COUNT(*) FROM questions q WHERE q.unit_id = u.id) AS question_count
                FROM units u
                WHERE u.course_id = ?
                ORDER BY u.sort_order ASC, u.unit_number ASC
                """,
                (course["id"],),
            ).fetchall()
            units = []
            completed_count = 0
            total_words = 0
            for u in unit_rows:
                ud = dict(u)
                total_words += ud["word_count"]
                p = progress_map.get(ud["id"])
                ud["completed"] = bool(p and p["completed"])
                ud["quiz_score"] = p["quiz_score"] if p else 0
                ud["quiz_total"] = p["quiz_total"] if p else 0
                if ud["completed"]:
                    completed_count += 1
                units.append(ud)

            total_units = len(units)
            course["units"] = units
            course["unit_count"] = total_units
            course["word_count"] = total_words
            course["completed_units"] = completed_count
            course["progress_percent"] = round((completed_count / total_units) * 100) if total_units else 0
            result.append(course)
    return {"courses": result}


@router.get("/units/{unit_id}")
def get_unit_detail(unit_id: int, user: dict | None = Depends(get_optional_user)):
    with db_session() as conn:
        unit_row = conn.execute("SELECT * FROM units WHERE id = ?", (unit_id,)).fetchone()
        if not unit_row:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Unit topilmadi")
        unit = dict(unit_row)

        course_row = conn.execute("SELECT id, slug, title_uz, title_en, level FROM courses WHERE id = ?", (unit["course_id"],)).fetchone()
        unit["course"] = dict(course_row) if course_row else None

        mastery_map: dict[int, str] = {}
        unit_progress = None
        if user:
            for r in conn.execute(
                "SELECT word_id, status FROM user_word_mastery WHERE user_id = ?",
                (user["id"],),
            ).fetchall():
                mastery_map[r["word_id"]] = r["status"]
            prog = conn.execute(
                "SELECT completed, quiz_score, quiz_total FROM user_unit_progress WHERE user_id = ? AND unit_id = ?",
                (user["id"], unit_id),
            ).fetchone()
            unit_progress = dict(prog) if prog else None

        vocab_rows = conn.execute("SELECT * FROM vocabulary WHERE unit_id = ? ORDER BY id ASC", (unit_id,)).fetchall()
        vocabulary = []
        for v in vocab_rows:
            vd = dict(v)
            vd["mastery"] = mastery_map.get(vd["id"], "new")
            vocabulary.append(vd)

        q_rows = conn.execute(
            "SELECT id, prompt, options_json, correct_index, explanation_uz, explanation_en, topic_tag FROM questions WHERE unit_id = ? ORDER BY id ASC",
            (unit_id,),
        ).fetchall()
        questions = []
        for q in q_rows:
            qd = dict(q)
            qd["options"] = json.loads(qd.pop("options_json"))
            questions.append(qd)

        unit["vocabulary"] = vocabulary
        unit["questions"] = questions
        unit["progress"] = unit_progress or {"completed": False, "quiz_score": 0, "quiz_total": len(questions)}
    return {"unit": unit}


@router.post("/units/{unit_id}/submit")
def submit_unit_quiz(unit_id: int, req: UnitQuizSubmitRequest, user: dict | None = Depends(get_optional_user)):
    with db_session() as conn:
        unit_row = conn.execute("SELECT id FROM units WHERE id = ?", (unit_id,)).fetchone()
        if not unit_row:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Unit topilmadi")

        q_rows = conn.execute(
            "SELECT id, prompt, options_json, correct_index, explanation_uz, explanation_en, topic_tag FROM questions WHERE unit_id = ? ORDER BY id ASC",
            (unit_id,),
        ).fetchall()
        if not q_rows:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Bu unitda savollar yo'q")

        score = 0
        details = []
        for q in q_rows:
            qid = q["id"]
            selected = req.answers.get(qid)
            is_correct = selected is not None and int(selected) == int(q["correct_index"])
            if is_correct:
                score += 1
            details.append(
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
        completed = 1 if percentage >= 60 else 0

        if user:
            conn.execute(
                """
                INSERT INTO user_unit_progress (user_id, unit_id, completed, quiz_score, quiz_total, updated_at)
                VALUES (?, ?, ?, ?, ?, datetime('now'))
                ON CONFLICT(user_id, unit_id) DO UPDATE SET
                    completed = MAX(user_unit_progress.completed, excluded.completed),
                    quiz_score = MAX(user_unit_progress.quiz_score, excluded.quiz_score),
                    quiz_total = excluded.quiz_total,
                    updated_at = datetime('now')
                """,
                (user["id"], unit_id, completed, score, total),
            )
            xp_earned = score * 15 + (25 if completed else 5)
            conn.execute("UPDATE users SET xp = xp + ? WHERE id = ?", (xp_earned, user["id"]))
        else:
            xp_earned = 0

    return {
        "unit_id": unit_id,
        "score": score,
        "total": total,
        "percentage": percentage,
        "completed": bool(completed),
        "xp_earned": xp_earned,
        "saved": bool(user),
        "details": details,
    }


@router.post("/flashcards/mastery")
def update_word_mastery(req: WordMasteryRequest, user: dict = Depends(get_current_user)):
    with db_session() as conn:
        word = conn.execute("SELECT id FROM vocabulary WHERE id = ?", (req.word_id,)).fetchone()
        if not word:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="So'z topilmadi")

        conn.execute(
            """
            INSERT INTO user_word_mastery (user_id, word_id, status, updated_at)
            VALUES (?, ?, ?, datetime('now'))
            ON CONFLICT(user_id, word_id) DO UPDATE SET
                status = excluded.status,
                updated_at = datetime('now')
            """,
            (user["id"], req.word_id, req.status),
        )
        if req.status == "mastered":
            conn.execute("UPDATE users SET xp = xp + 5 WHERE id = ?", (user["id"],))
    return {"word_id": req.word_id, "status": req.status}
