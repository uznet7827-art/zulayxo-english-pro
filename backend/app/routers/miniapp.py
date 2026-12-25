from __future__ import annotations

import hashlib
import hmac
import json
import time
from typing import Any
from urllib.parse import parse_qsl, quote

from fastapi import APIRouter, Depends, File, Form, Header, HTTPException, Query, Request, UploadFile
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel, Field

from ..bot.config import get_bot_settings
from ..bot.db import (
    _apply_answer_metrics,
    clear_all_errors,
    count_pending_errors,
    count_srs_mastered,
    db_session,
    delete_custom_quiz,
    estimate_cefr_and_ielts,
    get_bot_unit,
    get_bot_unit_questions,
    get_custom_quiz_with_questions,
    get_daily_10_questions,
    get_diagnostic_20_questions,
    get_access,
    get_leaderboard,
    get_marathon_50_questions,
    get_player_rank_badge,
    get_smart_adaptive_questions,
    get_topic_breakdown,
    get_user_rank_and_stats,
    can_open_category,
    list_bot_categories,
    list_category_units,
    list_custom_quizzes,
    list_english_cards,
    list_error_notebook,
    list_srs_vocabulary,
    record_srs_review,
    refund_tts_play,
    take_tts_play,
    tts_daily_limit,
    resolve_answer_key,
    save_custom_quiz,
    search_english_cards,
    upsert_tg_user,
    GUEST_TG_ID,
    award_bonus_xp,
)
from ..bot.pdf_gen import generate_study_pdf, generate_topic_certificate_pdf
from ..bot.quiz_parser import parse_quiz_bytes, parse_quiz_from_text
from ..bot.vocab_service import lookup_word_with_audio, synthesize_pronunciation_mp3

router = APIRouter(prefix="/api/miniapp", tags=["miniapp"])

ALLOWED_PDF_KINDS = {"idioms_cards", "vocab", "collocations", "grammar"}


class QuizAnswerPayload(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=400)
    options: list[str] = Field(default_factory=list)
    correct_index: int = Field(..., ge=0, le=5)
    chosen_option: int = Field(..., ge=0, le=5)
    explanation: str = ""
    topic_label: str = "Umumiy"


class SrsReviewPayload(BaseModel):
    word_id: int = Field(..., ge=1)
    remembered: bool


class CustomQuizTextPayload(BaseModel):
    title: str = Field(default="Mening quizim", max_length=80)
    raw_text: str = Field(..., min_length=5, max_length=80000)


class BonusXpPayload(BaseModel):
    amount: int = Field(default=25, ge=5, le=25)
    milestone_key: str = Field(default="", max_length=72)


def _verify_telegram_init_data(init_data: str, bot_token: str) -> dict[str, Any]:
    pairs = dict(parse_qsl(init_data, keep_blank_values=True))
    received_hash = pairs.pop("hash", None)
    if not received_hash or not bot_token:
        raise HTTPException(status_code=401, detail="Telegram WebApp autentifikatsiyasi yaroqsiz.")

    check_string = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret_key = hmac.new(b"WebAppData", bot_token.encode("utf-8"), hashlib.sha256).digest()
    expected_hash = hmac.new(secret_key, check_string.encode("utf-8"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected_hash, received_hash):
        raise HTTPException(status_code=401, detail="Telegram WebApp imzosi noto'g'ri.")

    auth_date = int(pairs.get("auth_date") or 0)
    if auth_date and abs(int(time.time()) - auth_date) > 7 * 86400:
        raise HTTPException(status_code=401, detail="Telegram WebApp sessiyasi eskirgan. Qayta oching.")

    raw_user = pairs.get("user")
    if not raw_user:
        raise HTTPException(status_code=401, detail="Telegram foydalanuvchi ma'lumoti topilmadi.")
    try:
        user_obj = json.loads(raw_user)
    except json.JSONDecodeError as exc:
        raise HTTPException(status_code=401, detail="Telegram user JSON buzilgan.") from exc

    tg_id = int(user_obj.get("id") or 0)
    if tg_id <= 0:
        raise HTTPException(status_code=401, detail="Telegram ID topilmadi.")

    return {
        "tg_id": tg_id,
        "username": user_obj.get("username"),
        "first_name": user_obj.get("first_name") or user_obj.get("last_name") or "Telegram Student",
        "is_telegram": True,
    }


def resolve_miniapp_actor(
    request: Request,
    x_telegram_init_data: str | None = Header(default=None, alias="X-Telegram-Init-Data"),
) -> dict[str, Any]:
    settings = get_bot_settings()
    if x_telegram_init_data and x_telegram_init_data.strip():
        actor = _verify_telegram_init_data(x_telegram_init_data.strip(), settings.token)
    else:
        client_host = request.client.host if request.client else ""
        host_hdr = (request.headers.get("host") or "").lower()
        forwarded = bool(request.headers.get("x-forwarded-for"))
        is_direct_local = (
            not forwarded
            and client_host in {"127.0.0.1", "::1", "localhost", "testclient"}
            and (host_hdr == "" or host_hdr.startswith(("127.0.0.1", "localhost", "testserver")))
        )
        if is_direct_local:
            actor = {
                "tg_id": settings.admin_chat_ids[0],
                "username": "preview_pro",
                "first_name": "Zulayxo Preview",
                "is_telegram": False,
            }
        else:
            actor = {
                "tg_id": GUEST_TG_ID,
                "username": "guest",
                "first_name": "Mehmon O'quvchi",
                "is_telegram": False,
            }

    upsert_tg_user(actor["tg_id"], actor["username"], actor["first_name"])
    return actor


def _serialize_profile(tg_id: int) -> dict[str, Any]:
    user, rank_pos, total_users = get_user_rank_and_stats(tg_id)
    access = get_access(user)
    cefr, acc_pct, ielts_band = estimate_cefr_and_ielts(
        user["correct_count"], user["answered_count"]
    )
    return {
        "tg_id": user["tg_id"],
        "username": user.get("username"),
        "first_name": user.get("first_name") or "O'quvchi",
        "xp": int(user.get("xp") or 0),
        "streak_days": int(user.get("streak_days") or 1),
        "answered_count": int(user.get("answered_count") or 0),
        "correct_count": int(user.get("correct_count") or 0),
        "accuracy_pct": acc_pct,
        "cefr": cefr,
        "ielts_band": ielts_band,
        "rank_badge": get_player_rank_badge(int(user.get("xp") or 0)),
        "rank_pos": rank_pos,
        "total_users": total_users,
        "pending_errors": count_pending_errors(tg_id),
        "srs_mastered": count_srs_mastered(tg_id),
        "is_premium": access["premium"],
        "access": access,
        "topic_radar": get_topic_breakdown(tg_id),
    }


@router.get("/bootstrap")
def miniapp_bootstrap(actor: dict[str, Any] = Depends(resolve_miniapp_actor)) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    categories = []
    owned = set(get_access(tg_id)["categories"])
    for cat in list_bot_categories():
        cat_item = dict(cat)
        units = list_category_units(cat["id"])
        if cat["id"] in owned:  # section bought separately: its lessons are open
            units = [{**u, "is_free": 1} for u in units]
        cat_item["units"] = units
        categories.append(cat_item)

    # Top 5 without a subscription, Top 50 with one.
    raw_leaders = get_leaderboard(limit=get_access(tg_id)["leaderboard_limit"])
    leaders = []
    for idx, row in enumerate(raw_leaders, start=1):
        cefr, acc_pct, ielts_band = estimate_cefr_and_ielts(
            row["correct_count"], row["answered_count"]
        )
        leaders.append(
            {
                "rank": idx,
                "tg_id": row["tg_id"],
                "first_name": row.get("first_name") or "O'quvchi",
                "username": row.get("username"),
                "xp": int(row.get("xp") or 0),
                "streak_days": int(row.get("streak_days") or 1),
                "accuracy_pct": acc_pct,
                "ielts_band": ielts_band,
                "cefr": cefr,
                "rank_badge": get_player_rank_badge(int(row.get("xp") or 0)),
                "is_me": row["tg_id"] == tg_id,
            }
        )

    srs_words = list_srs_vocabulary(tg_id)
    cards = list_english_cards("all")

    return {
        "actor": {
            "is_telegram": actor["is_telegram"],
            "bot_username": get_bot_settings().bot_username,
            "brand_title": get_bot_settings().brand_title,
            "subscribe_url": get_bot_settings().subscribe_url,
        },
        "profile": _serialize_profile(tg_id),
        "categories": categories,
        "custom_quizzes": list_custom_quizzes(tg_id),
        "leaderboard": leaders,
        "stats": {
            "cards_total": len(cards),
            "srs_total": len(srs_words),
            "total_questions": sum(int(c.get("q_count") or 0) for c in categories),
        },
    }


@router.get("/quiz")
def miniapp_get_quiz(
    mode: str = Query(default="smart"),
    source_id: int | None = Query(default=None),
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    rule_uz = ""
    is_free = 1
    locked = False
    free_only = not get_access(tg_id)["full_access"]
    if mode == "smart":
        title, questions = get_smart_adaptive_questions(tg_id, limit=10, free_only=free_only)
    elif mode == "diag20":
        title, questions = "Diagnostic Test · 20 savol", get_diagnostic_20_questions(free_only)
    elif mode == "daily10":
        title, questions = "Kunlik 10 savol Sprint", get_daily_10_questions(free_only)
    elif mode == "marathon50":
        title, questions = "50 savollik marafon", get_marathon_50_questions(free_only)
    elif mode == "errors":
        title, questions = "Xatolar ustida ishlash", list_error_notebook(tg_id, limit=20)
    elif mode == "unit":
        if source_id is None:
            raise HTTPException(status_code=400, detail="Unit ID ko'rsatilmagan.")
        unit = get_bot_unit(source_id)
        if not unit:
            raise HTTPException(status_code=404, detail="Unit topilmadi.")
        title = f"{unit['category_title']} · {unit['title']}"
        rule_uz = unit.get("rule_uz") or ""
        is_free = int(unit.get("is_free", 1))
        if is_free == 0 and not can_open_category(tg_id, int(unit["category_id"])):
            locked = True
            questions = []
        else:
            questions = get_bot_unit_questions(source_id)
    elif mode == "custom":
        if source_id is None:
            raise HTTPException(status_code=400, detail="Quiz ID ko'rsatilmagan.")
        qz, questions = get_custom_quiz_with_questions(source_id)
        # A custom quiz belongs to its author: others could open any quiz by guessing its ID.
        if not qz or (qz["owner_tg_id"] != tg_id and tg_id not in get_bot_settings().admin_chat_ids):
            raise HTTPException(status_code=404, detail="Custom quiz topilmadi.")
        title = qz["title"]
    else:
        raise HTTPException(status_code=400, detail=f"Noma'lum rejim: {mode}")

    return {
        "mode": mode,
        "source_id": source_id,
        "title": title,
        "rule_uz": rule_uz,
        "is_free": is_free,
        "locked": locked,
        "questions": questions,
    }


@router.post("/quiz/answer")
def miniapp_submit_answer(
    payload: QuizAnswerPayload,
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    # Never trust the client's correct_index: take the key from the server's banks.
    key = resolve_answer_key(tg_id, payload.prompt, payload.options)
    if key is None:
        raise HTTPException(status_code=400, detail="Savol topilmadi. Mashqni qaytadan oching.")
    correct_index = key["correct_index"]
    explanation = key["explanation"] or payload.explanation
    is_correct = payload.chosen_option == correct_index
    with db_session() as conn:
        xp_gain = _apply_answer_metrics(
            conn,
            tg_id=tg_id,
            username=actor["username"],
            first_name=actor["first_name"],
            is_correct=is_correct,
            prompt=payload.prompt,
            options=key["options"] or payload.options,
            correct_index=correct_index,
            explanation=explanation,
            topic_label=payload.topic_label or "Umumiy",
        )
    return {
        "is_correct": is_correct,
        "xp_gain": xp_gain,
        "correct_index": correct_index,
        "explanation": explanation,
        "profile": _serialize_profile(tg_id),
    }


@router.get("/errors")
def miniapp_list_errors(actor: dict[str, Any] = Depends(resolve_miniapp_actor)) -> dict[str, Any]:
    return {"items": list_error_notebook(actor["tg_id"], limit=30)}


@router.post("/errors/clear")
def miniapp_clear_errors(actor: dict[str, Any] = Depends(resolve_miniapp_actor)) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    cleared = clear_all_errors(tg_id)
    return {"cleared": cleared, "profile": _serialize_profile(tg_id)}


@router.get("/cards")
def miniapp_cards(
    kind: str = Query(default="all"),
    q: str = Query(default=""),
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    cards = search_english_cards(q) if q.strip() else list_english_cards(kind)
    return {
        "cards": cards,
        "srs_words": list_srs_vocabulary(tg_id),
    }


@router.post("/srs/review")
def miniapp_srs_review(
    payload: SrsReviewPayload,
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    review = record_srs_review(tg_id, payload.word_id, payload.remembered)
    return {
        "review": review,
        "profile": _serialize_profile(tg_id),
        "srs_words": list_srs_vocabulary(tg_id),
    }


@router.get("/dictionary")
async def miniapp_dictionary(
    word: str = Query(..., min_length=1, max_length=60),
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> dict[str, Any]:
    _ = actor
    lookup = await lookup_word_with_audio(word)
    cards = search_english_cards(word)
    clean_word = lookup.get("word") or word.strip()
    return {
        "lookup": lookup,
        "cards": cards,
        "audio_url": f"/api/miniapp/pronounce?text={quote(clean_word)}",
    }


@router.get("/pronounce")
async def miniapp_pronounce(
    text: str = Query(..., min_length=1, max_length=200),
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> Response:
    # Pronunciation counts against the daily limit for non-subscribers.
    allowed, left = take_tts_play(actor["tg_id"])
    if not allowed:
        raise HTTPException(
            status_code=429,
            detail=f"Bugungi {tts_daily_limit()} ta bepul talaffuz tugadi. Pro obuna bilan cheksiz.",
        )
    audio_bytes = await synthesize_pronunciation_mp3(text)
    if not audio_bytes:
        refund_tts_play(actor["tg_id"])
        raise HTTPException(status_code=503, detail="Ovozli talaffuzni yaratib bo'lmadi.")
    return Response(
        content=audio_bytes,
        media_type="audio/mpeg",
        headers={"Cache-Control": "private, no-store", "X-TTS-Left": str(left)},
    )


@router.get("/pdf/{kind}")
def miniapp_pdf(kind: str) -> FileResponse:
    if kind not in ALLOWED_PDF_KINDS:
        raise HTTPException(status_code=404, detail="Bunday PDF qo'llanma topilmadi.")
    pdf_path = generate_study_pdf(kind)
    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename=f"Zulayxo_{kind}.pdf",
    )


@router.get("/custom-quizzes")
def miniapp_list_custom_quizzes(actor: dict[str, Any] = Depends(resolve_miniapp_actor)) -> dict[str, Any]:
    return {"custom_quizzes": list_custom_quizzes(actor["tg_id"])}


@router.post("/custom-quizzes/parse-text")
def miniapp_create_custom_from_text(
    payload: CustomQuizTextPayload,
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    questions = parse_quiz_from_text(payload.raw_text)
    if not questions:
        raise HTTPException(
            status_code=400,
            detail="Savollar aniqlanmadi. Matnni `Savol? | A | B* | C | D` yoki raqamli ko'rinishda yuboring.",
        )
    qid = save_custom_quiz(tg_id, payload.title, questions)
    return {
        "quiz_id": qid,
        "title": payload.title.strip() or "Mening quizim",
        "question_count": min(len(questions), 200),
        "custom_quizzes": list_custom_quizzes(tg_id),
    }


@router.post("/custom-quizzes/upload")
async def miniapp_upload_custom_quiz(
    file: UploadFile = File(...),
    title: str = Form(default=""),
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    raw = await file.read()
    if not raw:
        raise HTTPException(status_code=400, detail="Fayl bo'sh.")
    if len(raw) > 5 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Fayl hajmi 5 MB dan oshmasligi kerak.")

    filename = file.filename or "quiz.txt"
    questions = parse_quiz_bytes(filename, raw)
    if not questions:
        raise HTTPException(
            status_code=400,
            detail="Fayldan savollar ajratib bo'lmadi. Word (.docx), Excel (.xlsx), TXT, CSV yoki PDF formatini tekshiring.",
        )

    quiz_title = title.strip() or filename.rsplit(".", 1)[0][:60]
    qid = save_custom_quiz(tg_id, quiz_title, questions)
    return {
        "quiz_id": qid,
        "title": quiz_title,
        "question_count": min(len(questions), 200),
        "custom_quizzes": list_custom_quizzes(tg_id),
    }


@router.delete("/custom-quizzes/{quiz_id}")
def miniapp_delete_custom_quiz(
    quiz_id: int,
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    deleted = delete_custom_quiz(quiz_id, tg_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Quiz topilmadi yoki o'chirib bo'lmadi.")
    return {"deleted": True, "custom_quizzes": list_custom_quizzes(tg_id)}


@router.get("/certificate")
def miniapp_download_certificate(
    title: str = Query(default="English Practice"),
    score: int = Query(default=0, ge=0),
    total: int = Query(default=1, ge=1),
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> FileResponse:
    tg_id = actor["tg_id"]
    user, _, _ = get_user_rank_and_stats(tg_id)
    cefr, _, _ = estimate_cefr_and_ielts(
        int((user or {}).get("correct_count") or 0),
        int((user or {}).get("answered_count") or 0),
    )
    student_name = (user or {}).get("first_name") or actor.get("first_name") or "O'quvchi"
    path = generate_topic_certificate_pdf(
        student_name=student_name,
        topic_title=title[:120],
        score=score,
        total=total,
        tg_id=tg_id,
        cefr_label=cefr,
    )
    return FileResponse(path, media_type="application/pdf", filename=path.name)


@router.post("/bonus-xp")
def miniapp_award_bonus_xp(
    payload: BonusXpPayload,
    actor: dict[str, Any] = Depends(resolve_miniapp_actor),
) -> dict[str, Any]:
    tg_id = actor["tg_id"]
    claim_key = payload.milestone_key.strip() or None
    awarded, xp_gain, _total_xp = award_bonus_xp(
        tg_id,
        payload.amount,
        claim_key=claim_key,
        username=actor.get("username"),
        first_name=actor.get("first_name"),
    )
    return {
        "awarded": awarded,
        "xp_gain": xp_gain,
        "profile": _serialize_profile(tg_id),
    }
