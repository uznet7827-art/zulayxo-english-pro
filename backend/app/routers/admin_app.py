from __future__ import annotations

import json
import os
import re
from typing import Any

from fastapi import APIRouter, Depends, File, Form, Header, HTTPException, Request, UploadFile
from pydantic import BaseModel, Field

from ..bot.ai_service import generate_quiz_from_plain_text_ai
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
    unit_number: int = Field(..., ge=1, le=99)
    title: str = Field(..., min_length=2, max_length=100)
    is_free: int = Field(default=1, ge=0, le=1)
    rule_uz: str = Field(default="", max_length=3000)


class UnitUpdate(BaseModel):
    title: str = Field(..., min_length=2, max_length=100)
    is_free: int = Field(default=1, ge=0, le=1)
    rule_uz: str = Field(default="", max_length=3000)


class QuestionCreate(BaseModel):
    unit_id: int = Field(..., ge=1)
    prompt: str = Field(..., min_length=3, max_length=300)
    options: list[str] = Field(..., min_length=2, max_length=4)
    correct_index: int = Field(..., ge=0, le=3)
    explanation: str = Field(default="", max_length=250)


def resolve_admin_actor(
    request: Request,
    x_telegram_init_data: str | None = Header(default=None, alias="X-Telegram-Init-Data"),
) -> dict[str, Any]:
    settings = get_bot_settings()
    admin_token = os.environ.get("ADMIN_BOT_TOKEN", "").strip() or settings.token
    if x_telegram_init_data and x_telegram_init_data.strip():
        actor = _verify_telegram_init_data(x_telegram_init_data.strip(), admin_token)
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
    raise HTTPException(status_code=401, detail="Admin autentifikatsiyasi talab qilinadi.")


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
                "SELECT tg_id, username, first_name, xp, vip_unlocked, answered_count, correct_count FROM tg_users ORDER BY xp DESC LIMIT 30"
            ).fetchall()
        ]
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


@router.put("/units/{unit_id}")
def admin_update_unit(
    unit_id: int,
    payload: UnitUpdate,
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    with db_session() as conn:
        res = conn.execute(
            "UPDATE bot_units SET title = ?, is_free = ?, rule_uz = ? WHERE id = ?",
            (payload.title.strip(), payload.is_free, payload.rule_uz.strip(), unit_id),
        )
        if res.rowcount == 0:
            raise HTTPException(status_code=404, detail="Dars topilmadi.")
        return {"ok": True}


@router.post("/questions")
def admin_create_question(
    payload: QuestionCreate,
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    with db_session() as conn:
        cur = conn.execute(
            "INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation) VALUES (?, ?, ?, ?, ?)",
            (
                payload.unit_id,
                payload.prompt.strip(),
                json.dumps([o.strip() for o in payload.options], ensure_ascii=False),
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
def admin_toggle_vip(
    tg_id: int,
    unlocked: bool = Form(...),
    _: dict[str, Any] = Depends(resolve_admin_actor),
) -> dict[str, Any]:
    ok = set_user_vip(tg_id, unlocked=unlocked)
    if not ok:
        raise HTTPException(status_code=404, detail="Foydalanuvchi topilmadi.")
    return {"ok": True, "vip_unlocked": unlocked}
