from __future__ import annotations

import json
import os
import re
from typing import Any

from fastapi import APIRouter, Depends, File, Form, Header, HTTPException, Request, UploadFile
from pydantic import BaseModel, Field

from ..bot import texts
from ..bot.ai_service import generate_quiz_from_plain_text_ai, generate_topic_rule_and_quiz_ai
from ..bot.config import get_bot_settings
from ..bot.db import (
    db_session,
    get_admin_overview,
    list_bot_categories,
    list_category_units,
    set_user_vip,
)
from ..bot.quiz_parser import parse_quiz_bytes
from .miniapp import _verify_telegram_init_data

router = APIRouter(prefix="/api/admin-app", tags=["admin-app"])


class CategoryCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=80)
    description: str = Field(default="", max_length=200)


class UnitCreate(BaseModel):
    category_id: int = Field(..., ge=1)
    unit_number: int = Field(..., ge=1, le=999)
    title: str = Field(..., min_length=2, max_length=100)
    is_free: int = Field(default=1, ge=0, le=1)
    rule_uz: str = Field(default="", max_length=3000)


class UnitUpdate(BaseModel):
    title: str = Field(..., min_length=2, max_length=100)
    is_free: int = Field(default=1, ge=0, le=1)
    rule_uz: str = Field(default="", max_length=3000)
    unit_number: int | None = Field(default=None, ge=1, le=999)


class TopicsAutoCreate(BaseModel):
    category_id: int = Field(..., ge=1)
    track: str = Field(default="grammar", pattern="^(grammar|vocabulary)$")
    topics_text: str = Field(..., min_length=2, max_length=15000)
    is_free: int = Field(default=0, ge=0, le=1)
    questions_per_topic: int = Field(default=3, ge=1, le=10)


class QuestionCreate(BaseModel):
    unit_id: int = Field(..., ge=1)
    prompt: str = Field(..., min_length=3, max_length=300)
    options: list[str] = Field(..., min_length=2, max_length=4)
    correct_index: int = Field(..., ge=0, le=3)
    explanation: str = Field(default="", max_length=250)


class QuestionUpdate(BaseModel):
    prompt: str = Field(..., min_length=3, max_length=300)
    options: list[str] = Field(..., min_length=2, max_length=4)
    correct_index: int = Field(..., ge=0, le=3)
    explanation: str = Field(default="", max_length=250)


class CategoryUpdate(BaseModel):
    title: str = Field(..., min_length=2, max_length=80)
    description: str = Field(default="", max_length=200)


class MovePayload(BaseModel):
    direction: str = Field(..., pattern="^(up|down)$")


class CardPayload(BaseModel):
    kind: str = Field(default="idiom", pattern="^(idiom|phrasal|nuance)$")
    term_en: str = Field(..., min_length=1, max_length=120)
    short_uz: str = Field(..., min_length=1, max_length=200)
    explanation_uz: str = Field(..., min_length=1, max_length=1500)
    example_text: str = Field(default="", max_length=500)


class VocabPayload(BaseModel):
    unit_id: int = Field(..., ge=1)
    word: str = Field(..., min_length=1, max_length=80)
    ipa: str = Field(default="", max_length=80)
    part_of_speech: str = Field(default="noun", max_length=30)
    translation_uz: str = Field(..., min_length=1, max_length=200)
    definition_en: str = Field(..., min_length=1, max_length=400)
    example_en: str = Field(..., min_length=1, max_length=300)
    example_uz: str = Field(..., min_length=1, max_length=300)


class TextPayload(BaseModel):
    value: str = Field(..., max_length=4000)


def _clean_options(options: list[str], correct_index: int) -> list[str]:
    opts = [o.strip() for o in options]
    if any(not o for o in opts):
        raise HTTPException(status_code=400, detail="Variantlar bo'sh bo'lmasin.")
    if len(set(o.lower() for o in opts)) != len(opts):
        raise HTTPException(status_code=400, detail="Variantlar bir xil bo'lmasin.")
    if correct_index >= len(opts):
        raise HTTPException(status_code=400, detail="To'g'ri javob variantlar ichida bo'lishi kerak.")
    return opts


def resolve_admin_actor(
    request: Request,
    x_telegram_init_data: str | None = Header(default=None, alias="X-Telegram-Init-Data"),
) -> dict[str, Any]:
    settings = get_bot_settings()
    if x_telegram_init_data and x_telegram_init_data.strip():
        # The panel can be opened from the admin bot or from the main bot's /admin.
        tokens = [t for t in (os.environ.get("ADMIN_BOT_TOKEN", "").strip(), settings.token) if t]
        actor = None
        for token in tokens:
            try:
                actor = _verify_telegram_init_data(x_telegram_init_data.strip(), token)
                break
            except HTTPException:
                continue
        if actor is None:
            raise HTTPException(
                status_code=401,
                detail="Telegram imzosi tekshirilmadi. Panelni bot ichidagi «Admin Studio» tugmasi orqali qayta oching.",
            )
        if actor["tg_id"] not in settings.admin_chat_ids:
            raise HTTPException(
                status_code=403,
                detail=f"Faqat adminlar kira oladi (sizning Telegram ID: {actor['tg_id']}).",
            )
        return actor

    client_host = request.client.host if request.client else ""
    host_hdr = (request.headers.get("host") or "").lower()
    forwarded = bool(request.headers.get("x-forwarded-for"))
    is_direct_local = (
        not forwarded
        and client_host in {"127.0.0.1", "::1", "localhost", "testclient"}
        and (host_hdr == "" or host_hdr.startswith(("127.0.0.1", "localhost", "testserver")))
    )
    if is_direct_local:
        return {"tg_id": settings.admin_chat_ids[0], "first_name": "Admin Preview", "is_telegram": False}
    raise HTTPException(
        status_code=401,
        detail="Telegram ma'lumoti kelmadi. Panelni bot ichidagi «👑 Admin Studio» (yoki «Admin App») tugmasi orqali oching.",
    )


@router.get("/overview")
def admin_app_overview(_: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    categories = []
    for cat in list_bot_categories():
        c = dict(cat)
        c["units"] = list_category_units(cat["id"])
        categories.append(c)

    with db_session() as conn:
        users = [
            dict(r)
            for r in conn.execute(
                "SELECT tg_id, username, first_name, xp, vip_unlocked, answered_count, correct_count FROM tg_users ORDER BY vip_unlocked DESC, xp DESC LIMIT 200"
            ).fetchall()
        ]
    admin_ids = set(get_bot_settings().admin_chat_ids)
    for u in users:
        u["is_admin"] = int(u["tg_id"]) in admin_ids  # admins get everything without a subscription
    users.sort(key=lambda u: (not u["is_admin"], not u["vip_unlocked"], -int(u["xp"] or 0)))
    return {
        "stats": get_admin_overview(),
        "categories": categories,
        "users": users,
    }


@router.post("/categories")
def admin_create_category(
    payload: CategoryCreate,
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    slug = re.sub(r"[^a-z0-9]+", "-", payload.title.lower()).strip("-") or "custom-section"
    with db_session() as conn:
        max_order = conn.execute("SELECT COALESCE(MAX(sort_order), 0) FROM bot_categories").fetchone()[0]
        cur = conn.execute(
            "INSERT INTO bot_categories (slug, title, description, sort_order) VALUES (?, ?, ?, ?)",
            (f"{slug}-{max_order + 1}", payload.title.strip(), payload.description.strip(), int(max_order) + 1),
        )
        return {"id": cur.lastrowid, "ok": True}


@router.post("/units")
def admin_create_unit(
    payload: UnitCreate,
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    with db_session() as conn:
        cur = conn.execute(
            "INSERT INTO bot_units (category_id, unit_number, title, is_free, rule_uz) VALUES (?, ?, ?, ?, ?)",
            (payload.category_id, payload.unit_number, payload.title.strip(), payload.is_free, payload.rule_uz.strip()),
        )
        return {"id": cur.lastrowid, "ok": True}


@router.post("/topics/auto-create")
async def admin_auto_create_topics(
    payload: TopicsAutoCreate,
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    with db_session() as conn:
        cat = conn.execute("SELECT id, title FROM bot_categories WHERE id = ?", (payload.category_id,)).fetchone()
        if not cat:
            raise HTTPException(status_code=404, detail="Bo'lim topilmadi.")
        existing_rows = conn.execute(
            "SELECT unit_number, title FROM bot_units WHERE category_id = ?",
            (payload.category_id,),
        ).fetchall()
        existing_titles = {str(r["title"]).strip().lower() for r in existing_rows}
        existing_nums = {int(r["unit_number"]) for r in existing_rows}

    raw_lines = [ln.strip() for ln in payload.topics_text.replace("\r", "").split("\n") if ln.strip()]
    if not raw_lines:
        raise HTTPException(status_code=400, detail="Kamida bitta mavzu nomini kiriting.")

    prefix_icon = "📘" if payload.track == "grammar" else "📚"
    tag_letter = "G" if payload.track == "grammar" else "V"
    base_offset = 100 if payload.track == "grammar" else 200

    created_units = 0
    created_questions = 0
    skipped = 0
    sources: dict[str, int] = {}

    for idx, line in enumerate(raw_lines[:60], start=1):
        num_match = re.match(r"^(\d+)[\.\)\-:\s]+(.+)$", line)
        num_val = int(num_match.group(1)) if num_match else idx
        raw_name = num_match.group(2).strip() if num_match else line

        generated = await generate_topic_rule_and_quiz_ai(
            raw_name,
            level_hint=str(cat["title"]),
            track=payload.track,
            count=payload.questions_per_topic,
        )
        final_title = generated["title"]
        if not re.match(r"^(?:📘|📚|G\d+|V\d+|Unit\s*\d+)", final_title):
            final_title = f"{prefix_icon} {tag_letter}{num_val} · {final_title}"

        if final_title.lower() in existing_titles:
            skipped += 1
            continue

        unit_num = base_offset + num_val
        while unit_num in existing_nums:
            unit_num += 1
        existing_nums.add(unit_num)
        existing_titles.add(final_title.lower())

        with db_session() as conn:
            unit_id = conn.execute(
                "INSERT INTO bot_units (category_id, unit_number, title, is_free, rule_uz) VALUES (?, ?, ?, ?, ?)",
                (payload.category_id, unit_num, final_title[:98], payload.is_free, generated["rule_uz"]),
            ).lastrowid
            for q in generated["questions"]:
                conn.execute(
                    "INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation) VALUES (?, ?, ?, ?, ?)",
                    (
                        unit_id,
                        q["prompt"][:295],
                        json.dumps(q["options"][:4], ensure_ascii=False),
                        int(q["correct_index"]),
                        q.get("explanation", "")[:240],
                    ),
                )
                created_questions += 1

        src = str(generated.get("source") or "template")
        sources[src] = sources.get(src, 0) + 1
        created_units += 1

    return {
        "ok": True,
        "created_units": created_units,
        "created_questions": created_questions,
        "skipped": skipped,
        "sources": sources,
    }


@router.put("/units/{unit_id}")
def admin_update_unit(
    unit_id: int,
    payload: UnitUpdate,
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    with db_session() as conn:
        res = conn.execute(
            "UPDATE bot_units SET title = ?, is_free = ?, rule_uz = ?, unit_number = COALESCE(?, unit_number) WHERE id = ?",
            (payload.title.strip(), payload.is_free, payload.rule_uz.strip(), payload.unit_number, unit_id),
        )
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="Dars topilmadi.")
        return {"ok": True}


@router.post("/questions")
def admin_create_question(
    payload: QuestionCreate,
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    opts = _clean_options(payload.options, payload.correct_index)
    with db_session() as conn:
        if not conn.execute("SELECT 1 FROM bot_units WHERE id = ?", (payload.unit_id,)).fetchone():
            raise HTTPException(status_code=404, detail="Dars topilmadi.")
        cur = conn.execute(
            "INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation) VALUES (?, ?, ?, ?, ?)",
            (
                payload.unit_id,
                payload.prompt.strip(),
                json.dumps(opts, ensure_ascii=False),
                payload.correct_index,
                payload.explanation.strip(),
            ),
        )
        return {"id": cur.lastrowid, "ok": True}


@router.post("/upload-pdf-to-unit")
async def admin_upload_pdf_to_unit(
    unit_id: int = Form(...),
    file: UploadFile = File(...),
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    raw = await file.read()
    if not raw:
        raise HTTPException(status_code=400, detail="Fayl bo'sh.")
    filename = file.filename or "material.pdf"
    questions = parse_quiz_bytes(filename, raw)

    if not questions and filename.lower().endswith(".pdf"):
        import io
        from pypdf import PdfReader

        reader = PdfReader(io.BytesIO(raw))
        extracted = "\n".join(page.extract_text() or "" for page in reader.pages[:10])
        questions = await generate_quiz_from_plain_text_ai(extracted, count=5)

    if not questions:
        raise HTTPException(status_code=400, detail="Fayldan savol tuzib bo'lmadi.")

    with db_session() as conn:
        for q in questions[:50]:
            conn.execute(
                "INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation) VALUES (?, ?, ?, ?, ?)",
                (
                    unit_id,
                    q["prompt"][:295],
                    json.dumps(q["options"][:4], ensure_ascii=False),
                    int(q["correct_index"]),
                    q.get("explanation", "")[:240],
                ),
            )
    return {"added": min(len(questions), 50), "ok": True}


@router.post("/users/{tg_id}/vip")
async def admin_toggle_vip(
    tg_id: int,
    request: Request,
    unlocked: bool = Form(...),
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    ok = set_user_vip(tg_id, unlocked=unlocked)
    if not ok:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi.")
    bot = getattr(request.app.state, "bot", None)
    if bot is not None:
        from ..bot.handlers import notify_vip_change

        await notify_vip_change(bot, tg_id, unlocked)
    return {"ok": True, "vip_unlocked": unlocked}


# ---------------------------------------------------------------------------
# Full editing: sections, lessons, questions
# ---------------------------------------------------------------------------


@router.put("/categories/{cat_id}")
def admin_update_category(
    cat_id: int, payload: CategoryUpdate, _: dict[str, Any] = Depends(resolve_admin_actor)
) -> dict[str, Any]:
    with db_session() as conn:
        res = conn.execute(
            "UPDATE bot_categories SET title = ?, description = ? WHERE id = ?",
            (payload.title.strip(), payload.description.strip(), cat_id),
        )
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="Bo'lim topilmadi.")
    return {"ok": True}


@router.delete("/categories/{cat_id}")
def admin_delete_category(cat_id: int, _: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        total = conn.execute("SELECT COUNT(*) FROM bot_categories").fetchone()[0]
        if total <= 1:
            # With no sections left the bot would re-create the original course on restart.
            raise HTTPException(status_code=400, detail="Kamida bitta bo'lim qolishi kerak.")
        res = conn.execute("DELETE FROM bot_categories WHERE id = ?", (cat_id,))
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="Bo'lim topilmadi.")
    return {"ok": True}


@router.post("/categories/{cat_id}/move")
def admin_move_category(
    cat_id: int, payload: MovePayload, _: dict[str, Any] = Depends(resolve_admin_actor)
) -> dict[str, Any]:
    with db_session() as conn:
        rows = [r["id"] for r in conn.execute("SELECT id FROM bot_categories ORDER BY sort_order ASC, id ASC")]
        if cat_id not in rows:
            raise HTTPException(status_code=404, detail="Bo'lim topilmadi.")
        i = rows.index(cat_id)
        j = i - 1 if payload.direction == "up" else i + 1
        if 0 <= j < len(rows):
            rows[i], rows[j] = rows[j], rows[i]
        for order, rid in enumerate(rows, start=1):
            conn.execute("UPDATE bot_categories SET sort_order = ? WHERE id = ?", (order, rid))
    return {"ok": True}


@router.delete("/units/{unit_id}")
def admin_delete_unit(unit_id: int, _: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        res = conn.execute("DELETE FROM bot_units WHERE id = ?", (unit_id,))
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="Dars topilmadi.")
    return {"ok": True}


@router.get("/units/{unit_id}/questions")
def admin_list_questions(unit_id: int, _: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        rows = conn.execute(
            "SELECT id, prompt, options_json, correct_index, explanation FROM bot_questions WHERE unit_id = ? ORDER BY id ASC",
            (unit_id,),
        ).fetchall()
    items = []
    for r in rows:
        d = dict(r)
        d["options"] = json.loads(d.pop("options_json") or "[]")
        items.append(d)
    return {"questions": items}


@router.put("/questions/{question_id}")
def admin_update_question(
    question_id: int, payload: QuestionUpdate, _: dict[str, Any] = Depends(resolve_admin_actor)
) -> dict[str, Any]:
    opts = _clean_options(payload.options, payload.correct_index)
    with db_session() as conn:
        res = conn.execute(
            "UPDATE bot_questions SET prompt = ?, options_json = ?, correct_index = ?, explanation = ? WHERE id = ?",
            (payload.prompt.strip(), json.dumps(opts, ensure_ascii=False), payload.correct_index,
             payload.explanation.strip(), question_id),
        )
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="Savol topilmadi.")
    return {"ok": True}


@router.delete("/questions/{question_id}")
def admin_delete_question(question_id: int, _: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        res = conn.execute("DELETE FROM bot_questions WHERE id = ?", (question_id,))
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="Savol topilmadi.")
    return {"ok": True}


# ---------------------------------------------------------------------------
# Idiom cards and SRS vocabulary
# ---------------------------------------------------------------------------


@router.get("/cards")
def admin_list_cards(_: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        rows = conn.execute(
            "SELECT id, kind, term_en, short_uz, explanation_uz, example_text FROM english_cards ORDER BY kind, id"
        ).fetchall()
    return {"cards": [dict(r) for r in rows]}


@router.post("/cards")
def admin_create_card(payload: CardPayload, _: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        cur = conn.execute(
            "INSERT INTO english_cards (kind, term_en, short_uz, explanation_uz, example_text) VALUES (?, ?, ?, ?, ?)",
            (payload.kind, payload.term_en.strip(), payload.short_uz.strip(),
             payload.explanation_uz.strip(), payload.example_text.strip()),
        )
    return {"id": cur.lastrowid, "ok": True}


@router.put("/cards/{card_id}")
def admin_update_card(
    card_id: int, payload: CardPayload, _: dict[str, Any] = Depends(resolve_admin_actor)
) -> dict[str, Any]:
    with db_session() as conn:
        res = conn.execute(
            "UPDATE english_cards SET kind = ?, term_en = ?, short_uz = ?, explanation_uz = ?, example_text = ? WHERE id = ?",
            (payload.kind, payload.term_en.strip(), payload.short_uz.strip(),
             payload.explanation_uz.strip(), payload.example_text.strip(), card_id),
        )
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="Karta topilmadi.")
    return {"ok": True}


@router.delete("/cards/{card_id}")
def admin_delete_card(card_id: int, _: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        if conn.execute("SELECT COUNT(*) FROM english_cards").fetchone()[0] <= 1:
            # An empty card table is refilled with the original cards on restart.
            raise HTTPException(status_code=400, detail="Kamida bitta karta qolishi kerak.")
        res = conn.execute("DELETE FROM english_cards WHERE id = ?", (card_id,))
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="Karta topilmadi.")
    return {"ok": True}


@router.get("/vocab")
def admin_list_vocab(_: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        words = conn.execute(
            """
            SELECT v.id, v.unit_id, u.title_uz AS topic, v.word, v.ipa, v.part_of_speech,
                   v.translation_uz, v.definition_en, v.example_en, v.example_uz
            FROM vocabulary v JOIN units u ON u.id = v.unit_id
            ORDER BY v.id
            """
        ).fetchall()
        topics = conn.execute("SELECT id, title_uz FROM units ORDER BY id").fetchall()
    return {"words": [dict(w) for w in words], "topics": [dict(t) for t in topics]}


def _check_topic(conn, unit_id: int) -> None:
    if not conn.execute("SELECT 1 FROM units WHERE id = ?", (unit_id,)).fetchone():
        raise HTTPException(status_code=400, detail="Mavzu topilmadi.")


@router.post("/vocab")
def admin_create_vocab(payload: VocabPayload, _: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        _check_topic(conn, payload.unit_id)
        cur = conn.execute(
            """
            INSERT INTO vocabulary (unit_id, word, ipa, part_of_speech, translation_uz, definition_en, example_en, example_uz)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (payload.unit_id, payload.word.strip(), payload.ipa.strip(), payload.part_of_speech.strip() or "noun",
             payload.translation_uz.strip(), payload.definition_en.strip(), payload.example_en.strip(),
             payload.example_uz.strip()),
        )
    return {"id": cur.lastrowid, "ok": True}


@router.put("/vocab/{word_id}")
def admin_update_vocab(
    word_id: int, payload: VocabPayload, _: dict[str, Any] = Depends(resolve_admin_actor)
) -> dict[str, Any]:
    with db_session() as conn:
        _check_topic(conn, payload.unit_id)
        res = conn.execute(
            """
            UPDATE vocabulary SET unit_id = ?, word = ?, ipa = ?, part_of_speech = ?, translation_uz = ?,
                   definition_en = ?, example_en = ?, example_uz = ?
            WHERE id = ?
            """,
            (payload.unit_id, payload.word.strip(), payload.ipa.strip(), payload.part_of_speech.strip() or "noun",
             payload.translation_uz.strip(), payload.definition_en.strip(), payload.example_en.strip(),
             payload.example_uz.strip(), word_id),
        )
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="So'z topilmadi.")
    return {"ok": True}


@router.delete("/vocab/{word_id}")
def admin_delete_vocab(word_id: int, _: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    with db_session() as conn:
        conn.execute("DELETE FROM tg_srs_vocab WHERE word_id = ?", (word_id,))
        res = conn.execute("DELETE FROM vocabulary WHERE id = ?", (word_id,))
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="So'z topilmadi.")
    return {"ok": True}


# ---------------------------------------------------------------------------
# Bot texts and button labels
# ---------------------------------------------------------------------------


@router.get("/texts")
def admin_list_texts(_: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    return {"texts": texts.admin_listing()}


@router.put("/texts/{key}")
def admin_update_text(
    key: str, payload: TextPayload, _: dict[str, Any] = Depends(resolve_admin_actor)
) -> dict[str, Any]:
    try:
        texts.set_text(key, payload.value)
    except texts.TextError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"ok": True, "value": texts.get(key)}


@router.delete("/texts/{key}")
def admin_reset_text(key: str, _: dict[str, Any] = Depends(resolve_admin_actor)) -> dict[str, Any]:
    try:
        texts.reset_text(key)
    except texts.TextError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {"ok": True, "value": texts.get(key)}

