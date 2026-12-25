from __future__ import annotations

import asyncio
from datetime import datetime
import html
import io
import logging
import random
import secrets
from contextlib import suppress
from pathlib import Path
from typing import Any

from aiogram import Bot, Dispatcher, F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    BotCommand,
    BufferedInputFile,
    CallbackQuery,
    FSInputFile,
    MenuButtonCommands,
    MenuButtonDefault,
    MenuButtonWebApp,
    Message,
    PollAnswer,
    WebAppInfo,
)

from . import db, keyboards, texts, pdf_gen, quiz_parser, vocab_service
from .config import BotSettings, get_bot_settings

logger = logging.getLogger("linguapeak.bot")
router = Router()

BRAND_DISPLAY_NAME = "Zulayho Teaches English"

MOTIVATIONS = [
    "\"Har kuni 10 ta Cambridge C1 savoli va 5 ta yangi ibora — 30 kunda nutq va imtihon darajangizni sezilarli oshiradi.\"",
    "\"Haqiqiy ravonlik qoidalarni yodlashda emas, tabiiy kollokatsiyalar va kontekstda ko‘ra bilishdadir.\"",
    "\"Xato qilishdan cho‘chimang: har bir xato Xato Laboratoriyasida keyingi yutuqqa aylanadi.\"",
    "\"Britaniya talaffuzini tinglab, darhol misol gap bilan takrorlash lug‘atni xotirada 3 baravar uzoq saqlaydi.\"",
]


class QuizCreateState(StatesGroup):
    waiting_input = State()
    waiting_title = State()


class CardSearchState(StatesGroup):
    waiting_query = State()


class VocabLookupState(StatesGroup):
    waiting_word = State()


class AdminBroadcastState(StatesGroup):
    waiting_text = State()


class AiTutorState(StatesGroup):
    chatting = State()


_ACTIVE_QUIZ_STOPS: dict[int, asyncio.Event] = {}
# Poll runs used to keep sending all questions (up to 50 x 31s) even when
# nobody answered. They now stop by themselves after this many unanswered polls.
POLL_MAX_UNANSWERED = 2
POLL_WAIT_PRIVATE = 31.0
POLL_WAIT_GROUP = 22.0


def _stop_active_poll(chat_id: int) -> bool:
    """Stop the poll run going on in this chat, if any."""
    ev = _ACTIVE_QUIZ_STOPS.get(chat_id)
    if ev and not ev.is_set():
        ev.set()
        return True
    return False
_ACTIVE_POLL_WAITS: dict[str, tuple[asyncio.Event, dict[str, Any]]] = {}


def _shorten(text: str, limit: int) -> str:
    """Cut text to limit with a single ellipsis, only when it is too long."""
    text = (text or "").strip()
    if len(text) <= limit:
        return text
    return text[:limit].rstrip(" .") + "…"


def _bar(pct: int, width: int = 10) -> str:
    filled = max(0, min(width, round(pct * width / 100)))
    return "█" * filled + "░" * (width - filled)


def _card_progress_dots(current: int, total: int, correct: int) -> str:
    done = min(total, current)
    blocks = "🟩" * min(correct, done) + "🟧" * max(0, done - correct) + "⬜" * max(0, min(10, total) - min(10, done))
    return blocks[:10]


def _welcome_text(user: dict[str, Any]) -> str:
    return texts.html_text(
        "welcome",
        name=user.get("first_name") or "Learner",
        brand=BRAND_DISPLAY_NAME,
        streak=user["streak_days"],
        xp=user["xp"],
        badge=db.get_player_rank_badge(int(user["xp"])),
    )


def _access_status(access: dict[str, Any]) -> str:
    if access["premium"]:
        return "💎 Premium obuna faol"
    owned = [c["title"] for cid in access.get("categories", []) if (c := db.get_bot_category(cid))]
    extra = f"\n📘 Ochiq bo‘limlar: {', '.join(owned)}" if owned else ""
    if access["trial_active"]:
        return f"⏳ Bepul sinov: {access['trial_days_left']} kun qoldi ({access['trial_ends_at']} gacha){extra}"
    return ("🔒 Bepul sinov tugagan" + extra) if owned else "🔒 Bepul sinov tugagan, obuna yo‘q"


def _with_subscribe_row(kb: InlineKeyboardMarkup | None) -> InlineKeyboardMarkup:
    """Add the subscribe button under an existing inline keyboard."""
    url = get_bot_settings().subscribe_url
    rows = list(kb.inline_keyboard) if kb else []
    rows.append(keyboards.subscribe_keyboard(url).inline_keyboard[0])
    return InlineKeyboardMarkup(inline_keyboard=rows)


async def _tts_allowed(message: Message | None, tg_id: int) -> bool:
    """Daily pronunciation limit for non-subscribers; tells the user when it's reached."""
    allowed, _left = db.take_tts_play(tg_id)
    if not allowed and message is not None:
        await message.answer(
            texts.html_text("tts_limit", limit=db.tts_daily_limit()),
            parse_mode="HTML",
            reply_markup=keyboards.subscribe_keyboard(get_bot_settings().subscribe_url),
        )
    return allowed


async def _send_paywall(message: Message) -> None:
    await message.answer(
        texts.html_text("paywall"),
        parse_mode="HTML",
        reply_markup=keyboards.subscribe_keyboard(get_bot_settings().subscribe_url),
    )


async def _safe_edit(cb: CallbackQuery, text: str, reply_markup=None) -> None:
    if not cb.message:
        return
    with suppress(TelegramBadRequest):
        await cb.message.edit_text(text, reply_markup=reply_markup, parse_mode="HTML")


async def _safe_answer(cb: CallbackQuery, text: str | None = None, show_alert: bool = False) -> None:
    with suppress(TelegramBadRequest):
        await cb.answer(text, show_alert=show_alert)


async def _ensure_user(msg_or_cb: Message | CallbackQuery, referred_by: int | None = None) -> tuple[dict[str, Any], int | None]:
    from_user = msg_or_cb.from_user
    if not from_user:
        raise ValueError("Missing from_user")
    return db.upsert_tg_user(
        from_user.id,
        from_user.username,
        from_user.first_name,
        referred_by=referred_by,
    )


def _resolve_question_set(
    kind: str,
    source_id: int,
    chunk_str: str,
    user_id: int,
) -> tuple[str, str, list[dict[str, Any]]]:
    # Without the trial or a subscription, mixed quizzes use only the 50 free questions.
    free_only = not db.get_access(user_id)["full_access"]
    if kind == "smart":
        label, all_qs = db.get_smart_adaptive_questions(user_id, limit=10, free_only=free_only)
        return label, "menu:cats", all_qs
    if kind == "diag20":
        return "CEFR & IELTS Diagnostika (20 savol)", "menu:cats", db.get_diagnostic_20_questions(free_only)
    if kind == "daily10":
        return "Kunlik 10 savol Sprint", "menu:cats", db.get_daily_10_questions(free_only)
    if kind == "marathon50":
        return "C1 & IELTS Grand Marathon (50 savol)", "menu:cats", db.get_marathon_50_questions(free_only)
    if kind == "errors":
        return "Xato Laboratoriyasi (Zaif savollar)", "menu:errors", db.list_error_notebook(user_id, limit=20)
    if kind == "bot":
        unit = db.get_bot_unit(source_id)
        all_qs = db.get_bot_unit_questions(source_id)
        title = unit["title"] if unit else "Quiz"
        back_cb = f"cat:{unit['category_id']}" if unit else "menu:cats"
    elif kind == "custom":
        qz, all_qs = db.get_custom_quiz_with_questions(source_id)
        if qz and qz["owner_tg_id"] != user_id and not db.is_admin(user_id):
            return "Shaxsiy Quiz", "menu:my_quizzes", []
        title = qz["title"] if qz else "Shaxsiy Quiz"
        back_cb = "menu:my_quizzes"
    else:
        return "Quiz", "menu:cats", []

    if not all_qs or chunk_str == "all":
        return title, back_cb, all_qs
    idx = int(chunk_str)
    start = idx * 10
    return f"{title} · {idx + 1}-qism", back_cb, all_qs[start : start + 10]


# --- Interactive Card Studio Renderers ---


def _render_question_card(sess: dict[str, Any], q_idx: int) -> tuple[str, Any]:
    questions = sess["questions"]
    total = len(questions)
    q = questions[q_idx]
    dots = _card_progress_dots(sess["answered_cnt"], min(10, total), sess["correct_cnt"])
    topic = html.escape((q.get("topic_label") or sess["title"])[:42])
    text = (
        f"🃏 <b>{html.escape(sess['title'])}</b>\n"
        f"{dots}  <b>{q_idx + 1}/{total}</b>  ·  ⚡ +{sess['xp_earned']} XP\n"
        f"<i>🏷 {topic}</i>\n\n"
        f"<b>{q_idx + 1}. {html.escape(q['prompt'])}</b>"
    )
    return text, keyboards.inline_question_keyboard(sess["session_id"], q_idx, q["options"])


def _render_feedback_card(res: dict[str, Any], session_id: str) -> tuple[str, Any]:
    q = res["question"]
    letters = ["A", "B", "C", "D"]
    c_idx = res["correct_idx"]
    c_letter = letters[c_idx] if c_idx < len(letters) else str(c_idx + 1)
    c_text = html.escape(q["options"][c_idx]) if c_idx < len(q["options"]) else ""

    status_line = (
        f"✅ <b>To‘g‘ri! (+{res['xp_gain']} XP)</b>"
        if res["is_correct"]
        else f"❌ <b>Xato!</b>  To‘g‘ri javob: <b>{c_letter}) {c_text}</b>  <i>(+{res['xp_gain']} XP)</i>"
    )
    expl = html.escape(q.get("explanation") or "Ushbu savol Xato Laboratoriyasida kuzatilmoqda.")
    dots = _card_progress_dots(res["answered_cnt"], min(10, res["total"]), res["correct_cnt"])
    milestone = res["answered_cnt"] if res["answered_cnt"] > 0 and res["answered_cnt"] % 10 == 0 else None
    milestone_banner = (
        f"\n\n🎉 <b>{milestone} ta savol marrasi! Pastdagi Bonus O'yinni o'ynab +25 XP oling 👇</b>"
        if milestone
        else ""
    )

    text = (
        f"🃏 <b>{html.escape(res['title'])}</b>\n"
        f"{dots}  <b>{res['answered_cnt']}/{res['total']}</b>  ·  🎯 {res['correct_cnt']} to‘g‘ri\n\n"
        f"<i>{html.escape(q['prompt'])}</i>\n\n"
        f"{status_line}\n\n"
        f"💡 <b>Tahlil:</b> {expl}"
        f"{milestone_banner}"
    )
    return text, keyboards.inline_feedback_keyboard(
        session_id, res["next_idx"], res["has_next"], res["total"], bonus_milestone=milestone
    )


def _render_summary_text(
    title: str,
    answered: int,
    correct: int,
    xp_gain: int,
    wrong_topics: list[str],
    user_id: int,
    label: str = "🏁 Mashq yakunlandi!",
) -> tuple[str, int]:
    pct = round(correct / answered * 100) if answered > 0 else 0
    err_total = db.count_pending_errors(user_id)
    weak_line = ""
    if wrong_topics:
        uniq = list(dict.fromkeys(wrong_topics))[:3]
        weak_line = "\n⚠️ <b>Mustahkamlash kerak:</b> " + ", ".join(html.escape(t) for t in uniq)

    # The level guess uses everything the learner has answered so far, not
    # just this short session, and only once there are enough answers.
    life = db.get_tg_user(user_id) or {}
    life_answered = int(life.get("answered_count") or 0)
    life_correct = int(life.get("correct_count") or 0)
    diag_block = ""
    if answered > 0:
        if life_answered >= db.MIN_ANSWERS_FOR_ESTIMATE:
            cefr, _, ielts_band = db.estimate_cefr_and_ielts(life_correct, life_answered)
            diag_block = (
                f"\n🎓 <b>CEFR daraja taxmini:</b> {html.escape(cefr)}\n"
                f"📊 <b>IELTS ko‘rsatkich taxmini:</b> {html.escape(ielts_band)}\n"
                f"<i>(jami {life_answered} ta javob asosida)</i>"
            )
        else:
            diag_block = (
                f"\n🎓 <b>Daraja taxmini:</b> kamida {db.MIN_ANSWERS_FOR_ESTIMATE} ta savol kerak "
                f"(hozir {life_answered} ta)"
            )
    txt = (
        f"<b>{label}</b>\n\n"
        f"📘 <b>{html.escape(title)}</b>\n"
        f"🎯 Natija: <b>{correct}/{answered}</b> ({pct}%)\n"
        f"✨ Jamg‘arildi: <b>+{xp_gain} XP</b>"
        f"{diag_block}"
        f"{weak_line}\n"
        f"🧠 Xato laboratoriyasida: <b>{err_total} ta savol</b>"
    )
    return txt, err_total


async def _send_topic_certificate(
    bot: Any,
    chat_id: int,
    user_id: int,
    title: str,
    correct: int,
    total: int,
) -> None:
    if total <= 0 or not hasattr(bot, "send_document"):
        return
    user = db.get_tg_user(user_id) or {}
    student_name = str(user.get("first_name") or "O'quvchi")
    cefr, _, _ = db.estimate_cefr_and_ielts(
        int(user.get("correct_count") or 0),
        int(user.get("answered_count") or 0),
    )
    with suppress(Exception):
        cert_path = await asyncio.to_thread(
            pdf_gen.generate_topic_certificate_pdf,
            student_name=student_name,
            topic_title=title,
            score=correct,
            total=total,
            tg_id=user_id,
            cefr_label=cefr,
        )
        await bot.send_document(
            chat_id,
            FSInputFile(cert_path),
            caption=(
                f"📜 <b>Sertifikat tayyor!</b>\n"
                f"📘 Mavzu: <b>{html.escape(title)}</b>\n"
                f"🎯 Natija: <b>{correct}/{total}</b>"
            ),
            parse_mode="HTML",
        )


# --- 30s Live Poll Runner ---


async def _launch_poll_sequence(
    bot: Bot,
    chat_id: int,
    user_id: int,
    chat_type: str,
    title: str,
    questions: list[dict[str, Any]],
    quiz_kind: str,
    source_id: int,
    replay_cb: str,
    back_cb: str,
) -> None:
    prev_stop = _ACTIVE_QUIZ_STOPS.get(chat_id)
    if prev_stop:
        prev_stop.set()

    stop_event = asyncio.Event()
    _ACTIVE_QUIZ_STOPS[chat_id] = stop_event

    total = len(questions)
    ctrl_msg = await bot.send_message(
        chat_id,
        f"⏱ <b>30s Poll Arena: {html.escape(title)}</b>\n<i>{total} ta savol</i>",
        reply_markup=keyboards.poll_stop_keyboard(chat_id),
        parse_mode="HTML",
    )

    stats_tracker: dict[str, Any] = {"answered": 0, "correct": 0, "xp": 0, "wrong_topics": []}
    open_poll_msg_id: int | None = None
    unanswered_in_row = 0
    idle_stopped = False
    try:
        for idx, q in enumerate(questions, 1):
            if stop_event.is_set():
                break

            prompt = f"[{idx}/{total}] {q['prompt']}"[:298]
            options = [str(o)[:98] for o in q["options"][:4]]
            correct_idx = int(q["correct_index"])
            if correct_idx >= len(options):
                correct_idx = 0
            expl = (q.get("explanation") or "")[:198] or None
            topic_label = q.get("topic_label") or title[:50]

            poll_msg = await bot.send_poll(
                chat_id=chat_id,
                question=prompt,
                options=options,
                type="quiz",
                correct_option_id=correct_idx,
                explanation=expl,
                is_anonymous=False,
                open_period=30,
                reply_markup=keyboards.poll_stop_keyboard(chat_id),
            )

            poll_id = poll_msg.poll.id
            open_poll_msg_id = poll_msg.message_id
            db.record_poll_dispatch(
                poll_id=poll_id,
                tg_id=chat_id,
                quiz_kind=quiz_kind,
                source_id=source_id,
                correct_index=correct_idx,
                prompt=q["prompt"],
                options=options,
                explanation=q.get("explanation") or "",
                topic_label=topic_label,
            )

            answered_ev = asyncio.Event()
            _ACTIVE_POLL_WAITS[poll_id] = (answered_ev, stats_tracker)
            wait_timeout = POLL_WAIT_PRIVATE if chat_type == "private" else POLL_WAIT_GROUP
            stop_task = asyncio.create_task(stop_event.wait())
            ans_task = asyncio.create_task(answered_ev.wait())
            try:
                done, pending = await asyncio.wait(
                    {stop_task, ans_task},
                    timeout=wait_timeout,
                    return_when=asyncio.FIRST_COMPLETED,
                )
                for p in pending:
                    p.cancel()
                if stop_event.is_set():
                    break
                if ans_task in done:
                    unanswered_in_row = 0
                    if idx < total:
                        await asyncio.sleep(1.0)
                elif chat_type == "private":
                    unanswered_in_row += 1
                    if unanswered_in_row >= POLL_MAX_UNANSWERED:
                        idle_stopped = True
                        break
            finally:
                _ACTIVE_POLL_WAITS.pop(poll_id, None)

        if (stop_event.is_set() or idle_stopped) and open_poll_msg_id is not None:
            # Close the poll that is still open instead of letting it run out its 30s.
            with suppress(Exception):
                await bot.stop_poll(chat_id=chat_id, message_id=open_poll_msg_id)

        with suppress(TelegramBadRequest):
            await bot.edit_message_reply_markup(chat_id=chat_id, message_id=ctrl_msg.message_id, reply_markup=None)

        summary_txt, err_total = _render_summary_text(
            title=title,
            answered=int(stats_tracker["answered"]),
            correct=int(stats_tracker["correct"]),
            xp_gain=int(stats_tracker["xp"]),
            wrong_topics=stats_tracker["wrong_topics"],
            user_id=user_id,
            label=(
                "⏹ Poll to‘xtatildi"
                if stop_event.is_set()
                else "⏸ Javob bo‘lmagani uchun poll to‘xtatildi"
                if idle_stopped
                else "🏁 Poll Arena yakunlandi!"
            ),
        )
        await bot.send_message(
            chat_id,
            summary_txt,
            reply_markup=keyboards.post_quiz_keyboard(replay_cb, back_cb, err_total),
            parse_mode="HTML",
        )
        if int(stats_tracker["answered"]) > 0 and chat_type == "private":
            await _send_topic_certificate(
                bot,
                chat_id,
                user_id,
                title,
                int(stats_tracker["correct"]),
                int(stats_tracker["answered"]),
            )
    except Exception:
        logger.exception("Poll Arena error in chat %s", chat_id)
    finally:
        if _ACTIVE_QUIZ_STOPS.get(chat_id) is stop_event:
            _ACTIVE_QUIZ_STOPS.pop(chat_id, None)


# --- Top-Level Navigation Commands & Reply Buttons ---


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext, bot: Bot) -> None:
    await state.clear()
    _stop_active_poll(message.chat.id)
    ref_id: int | None = None
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) > 1:
        raw_arg = parts[1].strip().removeprefix("ref_")
        if raw_arg.isdigit():
            ref_id = int(raw_arg)

    user, credited_ref = await _ensure_user(message, referred_by=ref_id)
    if credited_ref:
        with suppress(Exception):
            await bot.send_message(
                credited_ref,
                f"🎉 Hamkasbingiz <b>{html.escape(user['first_name'])}</b> {BRAND_DISPLAY_NAME} ga qo‘shildi (+50 XP)!",
                parse_mode="HTML",
            )

    settings = get_bot_settings()
    miniapp_url = f"{settings.public_web_url}/miniapp" if settings.is_https_web else None

    await message.answer(
        texts.html_text("menu_ready"),
        reply_markup=_main_kb(message, miniapp_url),
        parse_mode="HTML",
    )
    await message.answer(
        _welcome_text(user),
        reply_markup=keyboards.welcome_inline_keyboard(miniapp_url=miniapp_url, subscribe_url=settings.subscribe_url),
        parse_mode="HTML",
    )


@router.message(texts.MenuButton("btn_miniapp"))
async def msg_open_miniapp(message: Message, state: FSMContext) -> None:
    await state.clear()
    settings = get_bot_settings()
    if not settings.is_https_web:
        await message.answer("Mini App hozircha mavjud emas.")
        return
    await message.answer(
        "🚀 Mini App'ni quyidagi tugma orqali oching 👇",
        reply_markup=keyboards.miniapp_open_keyboard(f"{settings.public_web_url}/miniapp"),
    )


@router.message(Command("stop"))
async def cmd_stop(message: Message) -> None:
    if _stop_active_poll(message.chat.id):
        await message.answer("⏹ Poll to‘xtatilmoqda...")
    else:
        await message.answer("Hozir ishlayotgan poll yo‘q.")


async def _send_vip_prices(target: Message, user: dict[str, Any]) -> None:
    settings = get_bot_settings()
    access = db.get_access(user)
    await target.answer(
        texts.html_text(
            "subscribe_info",
            status=_access_status(access),
            price_one=settings.price_one,
            price_all=settings.price_all,
        ),
        parse_mode="HTML",
        reply_markup=keyboards.vip_prices_keyboard(
            settings.subscribe_url, int(user["tg_id"]), settings.price_one, settings.price_all
        ),
    )


@router.message(Command("obuna", "vip_olish"))
@router.message(texts.MenuButton("btn_subscribe"))
async def msg_subscribe(message: Message, state: FSMContext) -> None:
    await state.clear()
    user, _ = await _ensure_user(message)
    await _send_vip_prices(message, user)


@router.callback_query(F.data == "vip:prices")
async def cb_vip_prices(cb: CallbackQuery) -> None:
    user, _ = await _ensure_user(cb)
    await _safe_answer(cb)
    if cb.message:
        await _send_vip_prices(cb.message, user)


@router.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    _stop_active_poll(message.chat.id)
    settings = get_bot_settings()
    miniapp_url = f"{settings.public_web_url}/miniapp" if settings.is_https_web else None
    await message.answer(
        "Amal bekor qilindi. Menyudan tanlang 👇",
        reply_markup=_main_kb(message, miniapp_url),
    )


@router.message(Command("smart"))
@router.message(texts.MenuButton("btn_smart"))
async def msg_sprint_hub(message: Message, state: FSMContext) -> None:
    await state.clear()
    user, _ = await _ensure_user(message)
    errs = db.count_pending_errors(user["tg_id"])
    await message.answer(
        "⚡ <b>TEZKOR MASHQ STUDIYASI</b>\n\n"
        "• <b>Kartochka rejimi</b> — shovqinsiz, bitta xabar ichida darhol o‘zbekcha tahlil\n"
        "• <b>30s Poll Arena</b> — taymerli imtihon bosimi va guruh bellashuvlari uchun\n\n"
        f"🧠 Xato laboratoriyasida: <b>{errs} ta</b> takrorlanadigan savol",
        reply_markup=keyboards.sprint_hub_keyboard(),
        parse_mode="HTML",
    )


@router.message(Command("test20"))
async def cmd_test20(message: Message, state: FSMContext) -> None:
    await state.clear()
    user, _ = await _ensure_user(message)
    qs = db.get_diagnostic_20_questions(not db.get_access(user)["full_access"])
    sid = db.create_inline_quiz_session(user["tg_id"], "CEFR & IELTS Diagnostika (20 savol)", "diag20", 0, qs)
    sess = db.get_inline_quiz_session(sid)
    if sess:
        txt, kb = _render_question_card(sess, 0)
        await message.answer(txt, reply_markup=kb, parse_mode="HTML")


@router.message(Command("daily"))
async def cmd_daily(message: Message, state: FSMContext) -> None:
    await state.clear()
    user, _ = await _ensure_user(message)
    qs = db.get_daily_10_questions(not db.get_access(user)["full_access"])
    sid = db.create_inline_quiz_session(user["tg_id"], "Kunlik 10 savol Sprint", "daily10", 0, qs)
    sess = db.get_inline_quiz_session(sid)
    if sess:
        txt, kb = _render_question_card(sess, 0)
        await message.answer(txt, reply_markup=kb, parse_mode="HTML")


@router.message(Command("modules"))
@router.message(texts.MenuButton("btn_academy"))
async def cmd_academy(message: Message, state: FSMContext) -> None:
    await state.clear()
    settings = get_bot_settings()
    await _ensure_user(message)
    cats = db.list_bot_categories()
    await message.answer(
        f"🎓 <b>{BRAND_DISPLAY_NAME.upper()} · AKADEMIYA</b>\n\n"
        "Cambridge CAE, British Council Idioms, Error Spotting, IELTS Academic Style va Audio Lug‘at kutubxonasi:",
        reply_markup=keyboards.academy_keyboard(cats, settings.bot_username),
        parse_mode="HTML",
    )


@router.message(Command("errors"))
@router.message(texts.MenuButton("btn_errors"))
async def cmd_errors(message: Message, state: FSMContext) -> None:
    await state.clear()
    user, _ = await _ensure_user(message)
    await _send_error_lab(message.chat.id, user["tg_id"], message.bot)


async def _send_error_lab(chat_id: int, tg_id: int, bot: Bot) -> None:
    errs = db.list_error_notebook(tg_id, limit=20)
    topics = db.get_topic_breakdown(tg_id)
    radar = [f"<code>{_bar(t['pct'])}</code> {t['pct']}% · {html.escape(t['topic_label'][:30])}" for t in topics[:4]]

    if not errs:
        text = (
            "🧠 <b>XATO LABORATORIYASI</b>\n\n"
            "✅ Hozircha hal qilinmagan xato savol yo‘q!\n"
            "Testlarda adashilgan savollar avtomatik shu yerga tushadi — to‘g‘ri topganingizda laboratoriya uni yopadi."
        )
    else:
        preview = "\n".join(
            f"{i + 1}. <i>{html.escape(_shorten(e['prompt'], 72))}</i> (xato: {e['wrong_count']}×)"
            for i, e in enumerate(errs[:5])
        )
        text = (
            f"🧠 <b>XATO LABORATORIYASI — {len(errs)} ta savol</b>\n\n"
            f"{preview}\n\n"
            "<i>Kartochka yoki Poll rejimida yeching — to‘g‘ri javob berilgan savol avtomatik tozalanadi.</i>"
        )
    if radar:
        text += "\n\n📡 <b>Mavzular bo‘yicha aniqlik:</b>\n" + "\n".join(radar)

    await bot.send_message(
        chat_id, text, reply_markup=keyboards.error_lab_keyboard(len(errs)), parse_mode="HTML"
    )


# --- Pronunciation & SRS Flashcards Studio ---


def _format_srs_card(item: dict[str, Any], revealed: bool) -> str:
    lvl_badges = ["🆕 Yangi", "🌱 1-daraja", "📘 2-daraja", "🎓 3-daraja", "🏆 Mustahkam"]
    lvl_txt = lvl_badges[min(4, int(item.get("mastery_level", 0)))]
    ipa = f"  <code>{html.escape(item['ipa'])}</code>" if item.get("ipa") else ""
    header = (
        f"🎙 <b>SRS AKADEMIK LUG‘AT</b>  ·  {lvl_txt}\n"
        f"<i>{html.escape(item['unit_title'])}</i>\n\n"
        f"🔤 <b>{html.escape(item['word'])}</b>{ipa}  <i>({html.escape(item['part_of_speech'])})</i>\n"
    )
    if not revealed:
        return header + "\n<i>Avval ma’nosini eslab ko‘ring, so‘ng «Tarjima &amp; Misolni ochish» yoki «🔊 Talaffuz» bosing.</i>"
    return (
        header
        + f"\n🇺🇿 <b>Ma’nosi:</b> {html.escape(item['translation_uz'])}\n"
        f"🇬🇧 <b>Ta’rif:</b> {html.escape(item['definition_en'])}\n\n"
        f"💬 <b>Misol:</b> <i>{html.escape(item['example_en'])}</i>\n"
        f"↳ {html.escape(item['example_uz'])}"
    )


@router.message(Command("vocab"))
@router.message(texts.MenuButton("btn_vocab"))
async def cmd_vocab(message: Message, state: FSMContext) -> None:
    await state.clear()
    user, _ = await _ensure_user(message)
    items = db.list_srs_vocabulary(user["tg_id"])
    if not items:
        await message.answer("Lug‘at bazasi hozircha bo‘sh.")
        return
    card = items[0]
    await message.answer(
        _format_srs_card(card, revealed=False),
        reply_markup=keyboards.srs_vocab_keyboard(0, len(items), card["id"], card["word"], False),
        parse_mode="HTML",
    )


@router.message(Command("word"))
async def cmd_word_lookup(message: Message, state: FSMContext) -> None:
    await state.clear()
    await _ensure_user(message)
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2:
        await state.set_state(VocabLookupState.waiting_word)
        await message.answer("🔍 Istalgan inglizcha so‘zni yozing (masalan: <code>resilient</code> yoki <code>mitigate</code>):", parse_mode="HTML")
        return
    await _send_live_word_audio(message, parts[1])


@router.callback_query(F.data == "srs:lookup")
async def cb_srs_lookup(cb: CallbackQuery, state: FSMContext) -> None:
    await _safe_answer(cb)
    await state.set_state(VocabLookupState.waiting_word)
    if cb.message:
        await cb.message.answer("🔍 Qaysi inglizcha so‘zning talaffuzi va ma’nosi kerak? Yozing:", parse_mode="HTML")


@router.message(VocabLookupState.waiting_word, F.text)
async def msg_vocab_lookup_input(message: Message, state: FSMContext) -> None:
    q = (message.text or "").strip()
    if q.startswith("/"):
        await state.clear()
        return
    await state.clear()
    await _send_live_word_audio(message, q)


async def _send_live_word_audio(message: Message, raw_word: str) -> None:
    info = await vocab_service.lookup_word_with_audio(raw_word)
    word_to_say = info["word"] if info.get("found") else raw_word.strip()

    if info.get("found"):
        ipa = f"  <code>{html.escape(info['ipa'])}</code>" if info.get("ipa") else ""
        lines = [f"🎙 <b>{html.escape(info['word'])}</b>{ipa}"]
        if info.get("base_word"):
            lines.append(f"<i>(«{html.escape(info['base_word'])}» so‘zidan yasalgan)</i>")
        for m in info.get("meanings", []):
            pos = html.escape(m["pos"])
            defn = html.escape(m["definition"][:180])
            lines.append(f"\n• <i>({pos})</i> {defn}")
            if m.get("example"):
                lines.append(f"  💬 <i>«{html.escape(m['example'][:150])}»</i>")
        await message.answer("\n".join(lines), parse_mode="HTML")
    else:
        await message.answer(
            f"🎙 <b>{html.escape(word_to_say)}</b>\n"
            "📖 Bu so‘z lug‘atda topilmadi — ma’nosi va IPA yo‘q, faqat talaffuzini yuboraman.",
            parse_mode="HTML",
        )

    uid = message.from_user.id if message.from_user else message.chat.id
    if not await _tts_allowed(message, uid):
        return
    audio_bytes = await vocab_service.synthesize_pronunciation_mp3(word_to_say)
    if not audio_bytes:
        db.refund_tts_play(uid)
        await message.answer("🔇 Talaffuz audiosini hozir yaratib bo‘lmadi. Birozdan keyin qayta urinib ko‘ring.")
    else:
        ipa_suffix = f" ({info['ipa']})" if info.get("ipa") else ""
        await message.answer_audio(
            BufferedInputFile(audio_bytes, filename=f"{word_to_say}.mp3"),
            title=f"{word_to_say}{ipa_suffix}",
            performer=f"{BRAND_DISPLAY_NAME} (UK)",
        )


@router.callback_query(F.data.startswith("srs:v:"))
async def cb_srs_view(cb: CallbackQuery) -> None:
    await _safe_answer(cb)
    user, _ = await _ensure_user(cb)
    _, _, idx_str, rev_str = cb.data.split(":")
    items = db.list_srs_vocabulary(user["tg_id"])
    if not items:
        return
    idx = int(idx_str) % len(items)
    rev = rev_str == "1"
    card = items[idx]
    await _safe_edit(
        cb,
        _format_srs_card(card, rev),
        keyboards.srs_vocab_keyboard(idx, len(items), card["id"], card["word"], rev),
    )


@router.callback_query(F.data.startswith("srs:rate:"))
async def cb_srs_rate(cb: CallbackQuery) -> None:
    user, _ = await _ensure_user(cb)
    _, _, idx_str, wid_str, rem_str = cb.data.split(":")
    res = db.record_srs_review(user["tg_id"], int(wid_str), remembered=(rem_str == "1"))
    await _safe_answer(cb, f"+{res['xp']} XP · SRS yangilandi!")
    items = db.list_srs_vocabulary(user["tg_id"])
    if not items:
        return
    next_idx = (int(idx_str) + 1) % len(items)
    card = items[next_idx]
    await _safe_edit(
        cb,
        _format_srs_card(card, False),
        keyboards.srs_vocab_keyboard(next_idx, len(items), card["id"], card["word"], False),
    )


@router.callback_query(F.data.startswith("srs:say:"))
async def cb_srs_say(cb: CallbackQuery) -> None:
    word = cb.data.split(":", 2)[2]
    if not await _tts_allowed(cb.message if cb.message else None, cb.from_user.id):
        await _safe_answer(cb, "Bugungi talaffuz limiti tugadi")
        return
    await _safe_answer(cb, "🔊 Talaffuz yuborilmoqda...")
    info = await vocab_service.lookup_word_with_audio(word)
    audio_bytes = await vocab_service.synthesize_pronunciation_mp3(word)
    if not audio_bytes:
        db.refund_tts_play(cb.from_user.id)
    if audio_bytes and cb.message:
        ipa_suffix = f" ({info['ipa']})" if info.get("ipa") else ""
        await cb.message.answer_audio(
            BufferedInputFile(audio_bytes, filename="pronunciation.mp3"),
            title=f"{word}{ipa_suffix}",
            performer=f"{BRAND_DISPLAY_NAME} (UK)",
        )
    elif cb.message:
        await cb.message.answer(f"⚠️ «{html.escape(word)}» uchun audio yaratib bo‘lmadi.", parse_mode="HTML")


# --- Native Idioms, Phrasals & Confusable Words Browser ---


@router.message(Command("idioms"))
async def cmd_idioms(message: Message, state: FSMContext) -> None:
    await state.clear()
    await _ensure_user(message)
    cards = db.list_english_cards("all")
    if not cards:
        await message.answer("Kartochkalar bo‘sh.")
        return
    await message.answer(
        _format_english_card(cards[0]),
        reply_markup=keyboards.idiom_cards_keyboard("all", 0, len(cards), cards[0]["term_en"]),
        parse_mode="HTML",
    )


def _format_english_card(card: dict[str, Any]) -> str:
    kind_badges = {
        "idiom": "💬 NATIVE IDIOM (C1)",
        "phrasal": "🔗 PHRASAL VERB (B2–C1)",
        "nuance": "⚖️ CONFUSABLE NUANCE",
    }
    badge = kind_badges.get(card["kind"], "💡 ENGLISH EXPRESSION")
    return (
        f"<b>{badge}</b>\n\n"
        f"🇬🇧 <b>{html.escape(card['term_en'])}</b>\n"
        f"🇺🇿 <i>{html.escape(card['short_uz'])}</i>\n\n"
        f"💡 <b>Izoh:</b> {html.escape(card['explanation_uz'])}\n\n"
        f"🗣 <b>Misol:</b> <code>{html.escape(card['example_text'])}</code>"
    )


# --- Radar Profile & CEFR/IELTS Estimator ---


@router.message(Command("status"))
@router.message(Command("stats"))
@router.message(texts.MenuButton("btn_profile"))
async def cmd_profile_radar(message: Message, state: FSMContext) -> None:
    await state.clear()
    user, _ = await _ensure_user(message)
    await _send_radar_profile(message.chat.id, user["tg_id"], message.bot)


async def _send_radar_profile(chat_id: int, tg_id: int, bot: Bot) -> None:
    settings = get_bot_settings()
    user, rank, total = db.get_user_rank_and_stats(tg_id)
    ans = int(user["answered_count"])
    cor = int(user["correct_count"])
    cefr, pct, ielts_band = db.estimate_cefr_and_ielts(cor, ans)
    badge = db.get_player_rank_badge(int(user["xp"]))
    errs = db.count_pending_errors(tg_id)
    srs_done = db.count_srs_mastered(tg_id)
    topics = db.get_topic_breakdown(tg_id)

    radar_block = ""
    if topics:
        lines = []
        for i, t in enumerate(topics[:5]):
            marker = "🔥" if i == 0 and t["pct"] < 75 else "▫️"
            lines.append(f"{marker} <code>{_bar(t['pct'], 8)}</code> <b>{t['pct']}%</b> · {html.escape(t['topic_label'][:26])}")
        radar_block = "\n\n📡 <b>Bilim Radari (Eng zaifdan boshlab):</b>\n" + "\n".join(lines)

    await bot.send_message(
        chat_id,
        f"📈 <b>PROFIL &amp; CEFR RADARI</b>\n\n"
        f"👤 <b>{html.escape(user['first_name'])}</b>  ·  <code>ID: {user['tg_id']}</code>\n"
        f"🏷 Daraja: <b>{html.escape(badge)}</b>  ·  🔥 Streak: <b>{user['streak_days']} kun</b>\n"
        f"✨ XP: <b>{user['xp']}</b>  ·  🏅 O‘rin: <b>#{rank}/{total}</b>\n"
        f"{html.escape(_access_status(db.get_access(user)))}\n\n"
        f"🎓 <b>Taxminiy CEFR:</b> {html.escape(cefr)}\n"
        f"📊 <b>IELTS ko‘rsatkichi:</b> {html.escape(ielts_band)}\n"
        f"🎯 <b>Aniqlik:</b> {cor}/{ans} ({pct}%)  ·  🧠 Xatolar: {errs}  ·  🎙 SRS: {srs_done}"
        f"{radar_block}",
        reply_markup=keyboards.profile_radar_keyboard(tg_id, settings, has_weak=(errs > 0 or bool(topics))),
        parse_mode="HTML",
    )


@router.message(Command("pdf"))
async def cmd_pdf(message: Message, state: FSMContext) -> None:
    await state.clear()
    await _ensure_user(message)
    await message.answer(
        "📕 <b>PDF KUTUBXONA</b>\nYuklab olmoqchi bo‘lgan qo‘llanmani tanlang:",
        reply_markup=keyboards.pdf_menu_keyboard(),
        parse_mode="HTML",
    )


@router.message(Command("myquiz"))
async def cmd_myquiz(message: Message, state: FSMContext) -> None:
    await state.clear()
    user, _ = await _ensure_user(message)
    quizzes = db.list_custom_quizzes(user["tg_id"])
    await message.answer(
        f"📝 <b>SHAXSIY QUIZ TUZUVCHI</b>\nSizda <b>{len(quizzes)} ta</b> saqlangan quiz bor:",
        reply_markup=keyboards.my_quizzes_keyboard(quizzes),
        parse_mode="HTML",
    )


@router.message(Command("referral"))
async def cmd_referral(message: Message, state: FSMContext) -> None:
    await state.clear()
    settings = get_bot_settings()
    user, _ = await _ensure_user(message)
    link = f"https://t.me/{settings.bot_username}?start={user['tg_id']}"
    await message.answer(
        "🤝 <b>HAMKASBNI TAKLIF QILISH</b>\n\n"
        f"🔗 Havolangiz:\n<code>{link}</code>\n\n"
        f"Har bir do‘st uchun <b>+50 XP</b> · Jami taklif: <b>{user['referral_count']} ta</b>",
        reply_markup=keyboards.share_only_keyboard(user["tg_id"], settings),
        parse_mode="HTML",
    )


@router.message(Command("motivation"))
async def cmd_motivation(message: Message, state: FSMContext) -> None:
    await state.clear()
    await _ensure_user(message)
    await message.answer(f"🔥 {secrets.choice(MOTIVATIONS)}", parse_mode="HTML")


@router.message(Command("help"))
async def cmd_help(message: Message, state: FSMContext) -> None:
    await state.clear()
    await _ensure_user(message)
    await message.answer(texts.html_text("help", brand=BRAND_DISPLAY_NAME.upper()), parse_mode="HTML")


# --- Admin Commands ---


@router.message(Command("admin"))
async def cmd_admin(message: Message, state: FSMContext) -> None:
    await state.clear()
    if not message.from_user or not db.is_admin(message.from_user.id):
        return
    await _ensure_user(message)
    settings = get_bot_settings()
    admin_url = f"{settings.public_web_url}/admin-app" if settings.is_https_web else None
    await message.answer(_format_admin_text(), reply_markup=keyboards.admin_keyboard(admin_url), parse_mode="HTML")


def _format_admin_text() -> str:
    ov = db.get_admin_overview()
    return (
        f"👑 <b>ADMIN PANEL · {BRAND_DISPLAY_NAME.upper()}</b>\n\n"
        f"👥 Foydalanuvchilar: <b>{ov['tg_users']}</b>\n"
        f"📚 Savollar bazasi: <b>{ov['bot_questions']} ta</b>\n"
        f"💬 Idiom &amp; Nuance kartalari: <b>{ov['english_cards']} ta</b>\n"
        f"🎙 SRS takrorlashlar: <b>{ov['srs_reviews']} ta</b>\n"
        f"📝 Shaxsiy quizlar: <b>{ov['custom_quizzes']} ta</b>\n"
        f"🎯 Jami javoblar: <b>{ov['polls_answered']} ta</b>"
    )


@router.callback_query(F.data == "adm:refresh")
async def cb_admin_refresh(cb: CallbackQuery) -> None:
    if not cb.from_user or not db.is_admin(cb.from_user.id):
        await _safe_answer(cb)
        return
    await _safe_answer(cb, "Yangilandi")
    settings = get_bot_settings()
    admin_url = f"{settings.public_web_url}/admin-app" if settings.is_https_web else None
    await _safe_edit(cb, _format_admin_text(), keyboards.admin_keyboard(admin_url))


@router.callback_query(F.data == "adm:broadcast")
async def cb_admin_broadcast(cb: CallbackQuery, state: FSMContext) -> None:
    if not cb.from_user or not db.is_admin(cb.from_user.id):
        await _safe_answer(cb)
        return
    await _safe_answer(cb)
    await state.set_state(AdminBroadcastState.waiting_text)
    if cb.message:
        await cb.message.answer("📢 Barcha a’zolarga yuboriladigan xabarni yozing (/cancel bekor qilish):")


@router.message(AdminBroadcastState.waiting_text)
async def msg_admin_broadcast(message: Message, state: FSMContext) -> None:
    if not message.from_user or not db.is_admin(message.from_user.id):
        await state.clear()
        return
    text = (message.text or "").strip()
    if not text:
        return
    await state.clear()

    from ..database import db_session
    with db_session() as conn:
        ids = [r[0] for r in conn.execute("SELECT tg_id FROM tg_users").fetchall()]

    sent = 0
    for uid in ids:
        with suppress(Exception):
            await message.bot.send_message(uid, f"📢 <b>E’lon</b>\n\n{html.escape(text)}", parse_mode="HTML")
            sent += 1
    await message.answer(f"✅ {sent}/{len(ids)} a’zoga yuborildi.")


# --- Callbacks: Academy, Card Studio, Poll Arena, Errors, Idioms, PDF ---


@router.callback_query(F.data == "menu:cats")
async def cb_categories(cb: CallbackQuery) -> None:
    await _safe_answer(cb)
    settings = get_bot_settings()
    cats = db.list_bot_categories()
    await _safe_edit(
        cb,
        f"🎓 <b>{BRAND_DISPLAY_NAME.upper()} · AKADEMIYA</b>\n\nYo‘nalishni tanlang:",
        keyboards.academy_keyboard(cats, settings.bot_username),
    )


@router.callback_query(F.data.startswith("cat:"))
async def cb_category_units(cb: CallbackQuery) -> None:
    parts = cb.data.split(":")
    cat_id = int(parts[1])
    track = parts[2] if len(parts) > 2 else "all"
    page = int(parts[3]) if len(parts) > 3 and parts[3].isdigit() else 0
    user, _ = await _ensure_user(cb)
    cat = db.get_bot_category(cat_id)
    units = db.list_category_units(cat_id)
    if not cat:
        await _safe_answer(cb, "Bo‘lim topilmadi", show_alert=True)
        return
    if track == "all" and len(units) > 12:
        track = "grammar"
    track_label = {
        "grammar": "📘 Grammar (30 mavzu)",
        "vocab": "📚 Vocabulary (30 mavzu)",
    }.get(track, "Barcha mavzular")
    await _safe_answer(cb)
    await _safe_edit(
        cb,
        f"<b>{html.escape(cat['title'])}</b>\n<i>{html.escape(cat['description'])}</i>\n\nBo‘lim: <b>{track_label}</b> · Mavzuni tanlang:",
        keyboards.units_keyboard(
            units,
            has_full_access=db.can_open_category(user["tg_id"], cat_id),
            cat_id=cat_id,
            track=track,
            page=page,
        ),
    )


def _can_access_unit(user: dict[str, Any], unit: dict[str, Any], tg_id: int) -> bool:
    return bool(unit.get("is_free", 1)) or db.can_open_category(tg_id, int(unit["category_id"]))


@router.callback_query(F.data.startswith("bunit:"))
async def cb_unit_chunks(cb: CallbackQuery) -> None:
    unit_id = int(cb.data.split(":")[1])
    if not cb.from_user:
        await _safe_answer(cb)
        return
    user, _ = await _ensure_user(cb)
    unit = db.get_bot_unit(unit_id)
    if not unit:
        await _safe_answer(cb, "Unit topilmadi", show_alert=True)
        return
    if not _can_access_unit(user, unit, cb.from_user.id):
        await _safe_answer(cb, "🔒 Bu dars Premium obuna uchun!", show_alert=True)
        await _safe_edit(
            cb,
            f"🔒 <b>{html.escape(unit['title'])} — PREMIUM DARS</b>\n\n"
            "Bepul sinov muddatingiz tugagan. Premium darslarni ochish uchun obuna oling 👇",
            _with_subscribe_row(
                keyboards.units_keyboard(db.list_category_units(unit["category_id"]), cat_id=int(unit["category_id"]))
            ),
        )
        return

    qs = db.get_bot_unit_questions(unit_id)
    await _safe_answer(cb)
    rule_block = ""
    if unit.get("rule_uz"):
        rule_block = f"\n\n📖 <b>Mavzu Qoidasi va Tushuntirish:</b>\n<blockquote>{html.escape(unit['rule_uz'])}</blockquote>"
    await _safe_edit(
        cb,
        f"<b>{html.escape(unit['category_title'])}</b>\n"
        f"📘 {html.escape(unit['title'])} — <b>{len(qs)} ta savol</b>"
        f"{rule_block}\n\n"
        "🃏 <b>Kartochka</b> (bitta xabarda tezkor) yoki ⏱ <b>30s Poll</b> rejimini tanlang:",
        keyboards.chunks_keyboard("bot", unit_id, len(qs), f"cat:{unit['category_id']}"),
    )


@router.callback_query(F.data.startswith("card:"))
async def cb_start_inline_card_quiz(cb: CallbackQuery) -> None:
    if not cb.from_user:
        await _safe_answer(cb)
        return
    _, kind, source_id_str, chunk_str = cb.data.split(":")
    source_id = int(source_id_str)
    user, _ = await _ensure_user(cb)
    if kind == "bot":
        unit = db.get_bot_unit(source_id)
        if unit and not _can_access_unit(user, unit, cb.from_user.id):
            await _safe_answer(cb, "🔒 Bu dars Premium obuna uchun!", show_alert=True)
            return

    title, _back, selected = _resolve_question_set(kind, source_id, chunk_str, cb.from_user.id)
    if not selected:
        await _safe_answer(cb, "Ushbu bo‘limda hozircha savol yo‘q.", show_alert=True)
        return

    sid = db.create_inline_quiz_session(cb.from_user.id, title, kind, source_id, selected)
    sess = db.get_inline_quiz_session(sid)
    if not sess:
        await _safe_answer(cb, "Sessiya xatosi", show_alert=True)
        return

    await _safe_answer(cb, "Mashq boshlandi!")
    txt, kb = _render_question_card(sess, 0)
    await _safe_edit(cb, txt, kb)


@router.callback_query(F.data.startswith("iq:"))
async def cb_inline_quiz_answer(cb: CallbackQuery) -> None:
    if not cb.from_user:
        await _safe_answer(cb)
        return
    _, sid, q_idx_str, opt_str = cb.data.split(":")
    res = db.submit_inline_quiz_answer(
        session_id=sid,
        tg_id=cb.from_user.id,
        username=cb.from_user.username,
        first_name=cb.from_user.first_name,
        q_idx=int(q_idx_str),
        chosen_option=int(opt_str),
    )
    if not res:
        await _safe_answer(cb, "Bu savol allaqachon belgilangan")
        return
    await _safe_answer(cb, "✅ To‘g‘ri!" if res["is_correct"] else "❌ Xato")
    txt, kb = _render_feedback_card(res, sid)
    await _safe_edit(cb, txt, kb)


@router.callback_query(F.data.startswith("iqn:"))
async def cb_inline_quiz_next(cb: CallbackQuery) -> None:
    _, sid, next_str = cb.data.split(":")
    sess = db.get_inline_quiz_session(sid)
    if not sess:
        await _safe_answer(cb, "Mashq muddati tugagan", show_alert=True)
        return
    idx = int(next_str)
    if idx >= len(sess["questions"]):
        await cb_inline_quiz_finish(cb)
        return
    await _safe_answer(cb)
    txt, kb = _render_question_card(sess, idx)
    await _safe_edit(cb, txt, kb)


@router.callback_query(F.data.startswith("iqf:"))
async def cb_inline_quiz_finish(cb: CallbackQuery) -> None:
    if not cb.from_user:
        await _safe_answer(cb)
        return
    sid = cb.data.split(":")[1]
    sess = db.get_inline_quiz_session(sid)
    if not sess:
        await _safe_answer(cb, "Yakunlangan")
        return

    await _safe_answer(cb)
    replay_cb = f"card:{sess['quiz_kind']}:{sess['source_id']}:all"
    answered_cnt = int(sess["answered_cnt"])
    correct_cnt = int(sess["correct_cnt"])
    summary_txt, err_total = _render_summary_text(
        title=sess["title"],
        answered=answered_cnt,
        correct=correct_cnt,
        xp_gain=int(sess["xp_earned"]),
        wrong_topics=sess["wrong_topics"],
        user_id=cb.from_user.id,
        label="🏁 Interaktiv Mashq yakunlandi!",
    )
    cert_cb = f"cert:s:{sid}" if answered_cnt > 0 else None
    await _safe_edit(cb, summary_txt, keyboards.post_quiz_keyboard(replay_cb, "menu:cats", err_total, cert_cb=cert_cb))
    if answered_cnt > 0 and cb.message:
        await _send_topic_certificate(
            cb.bot,
            cb.message.chat.id,
            cb.from_user.id,
            sess["title"],
            correct_cnt,
            answered_cnt,
        )


@router.callback_query(F.data.startswith("cert:s:"))
async def cb_download_cert_session(cb: CallbackQuery) -> None:
    if not cb.from_user or not cb.message:
        await _safe_answer(cb)
        return
    sid = cb.data.split(":", 2)[2]
    sess = db.get_inline_quiz_session(sid)
    if not sess or int(sess["answered_cnt"]) <= 0:
        await _safe_answer(cb, "Sertifikat uchun avval testni yakunlang.", show_alert=True)
        return
    await _safe_answer(cb, "📜 Sertifikat tayyorlanmoqda...")
    await _send_topic_certificate(
        cb.bot,
        cb.message.chat.id,
        cb.from_user.id,
        sess["title"],
        int(sess["correct_cnt"]),
        int(sess["answered_cnt"]),
    )


_FALLBACK_GAME_PAIRS: list[tuple[str, str]] = [
    ("achieve", "erishmoq"),
    ("fluent", "ravon"),
    ("improve", "yaxshilamoq"),
    ("habit", "odat"),
    ("courage", "jasorat"),
    ("patient", "sabrli"),
    ("clarify", "aniqlashtirmoq"),
    ("consistent", "izchil"),
    ("reliable", "ishonchli"),
    ("inspire", "ilhomlantirmoq"),
    ("dedicate", "bag'ishlamoq"),
    ("milestone", "muhim marra"),
]


def _build_bonus_game_round(sid: str, milestone: int, step: int) -> tuple[str, list[tuple[str, bool]]]:
    """Deterministic 3-round English->Uzbek Word-Match Blitz round for every 10th question."""
    cards = db.search_english_cards("") or []
    pool = [(c["term_en"], c["short_uz"]) for c in cards if c.get("term_en") and c.get("short_uz")]
    if len(pool) < 6:
        pool = list(_FALLBACK_GAME_PAIRS)
    rng = random.Random(f"{sid}:{milestone}:{step}")
    chosen = rng.sample(pool, min(4, len(pool)))
    target_en, target_uz = chosen[0]
    options = [(target_uz, True)] + [(uz, False) for _, uz in chosen[1:4]]
    rng.shuffle(options)
    return target_en, options


@router.callback_query(F.data.startswith("game:"))
async def cb_bonus_game(cb: CallbackQuery) -> None:
    if not cb.from_user:
        await _safe_answer(cb)
        return
    parts = cb.data.split(":")
    action = parts[1]
    sid = parts[2]
    milestone = int(parts[3])
    sess = db.get_inline_quiz_session(sid)
    if not sess:
        await _safe_answer(cb, "Mashq sessiyasi tugagan", show_alert=True)
        return

    next_idx = int(sess["current_idx"])
    has_next = next_idx < len(sess["questions"])

    if action == "b":
        step, score = 0, 0
        await _safe_answer(cb, "🎮 Bonus O'yin boshlandi!")
    elif action == "p":
        prev_step = int(parts[4])
        was_ok = int(parts[5]) == 1
        prev_score = int(parts[6])
        score = prev_score + (1 if was_ok else 0)
        step = prev_step + 1
        await _safe_answer(cb, "✅ Ajoyib!" if was_ok else "💡 Keyingisida topasiz!")
        if step >= 3:
            claim_key = f"tg:{sid}:{milestone}"
            awarded, gain, total_xp = db.award_bonus_xp(
                cb.from_user.id,
                25,
                claim_key=claim_key,
                username=cb.from_user.username,
                first_name=cb.from_user.first_name,
            )
            xp_msg = f"+{gain} XP qo‘shildi! (Jami: {total_xp} XP)" if awarded else f"Bu bosqich bonusi allaqachon olingan (Jami: {total_xp} XP)"
            await _safe_edit(
                cb,
                f"🏆 <b>{milestone}-SAVOL BONUS O‘YINI YAKUNLANDI!</b>\n\n"
                f"🎯 Natija: <b>{score}/3</b> to‘g‘ri juftlik\n"
                f"⚡ Mukofot: <b>{html.escape(xp_msg)}</b>\n\n"
                "Tayyor bo‘lsangiz testni davom ettiring 👇",
                keyboards.bonus_game_done_keyboard(sid, next_idx, has_next),
            )
            return
    else:
        await _safe_answer(cb)
        return

    target_en, options = _build_bonus_game_round(sid, milestone, step)
    await _safe_edit(
        cb,
        f"🎮 <b>WORD-MATCH BLITZ · Raund {step + 1}/3</b>\n"
        f"🔥 Marra: <b>{milestone} ta savol</b>  ·  Mukofot: <b>+25 XP</b>\n\n"
        f"«<b>{html.escape(target_en)}</b>» so‘zi/iborasining ma’nosini toping 👇",
        keyboards.bonus_game_keyboard(sid, milestone, step, score, options, next_idx, has_next),
    )


@router.callback_query(F.data.startswith("run:"))
async def cb_run_poll_quiz(cb: CallbackQuery) -> None:
    if not cb.message or not cb.from_user:
        await _safe_answer(cb)
        return
    _, kind, source_id_str, chunk_str = cb.data.split(":")
    source_id = int(source_id_str)
    user, _ = await _ensure_user(cb)
    if kind == "bot":
        unit = db.get_bot_unit(source_id)
        if unit and not _can_access_unit(user, unit, cb.from_user.id):
            await _safe_answer(cb, "🔒 Bu dars Premium obuna uchun!", show_alert=True)
            return

    title, back_cb, selected = _resolve_question_set(kind, source_id, chunk_str, cb.from_user.id)
    if not selected:
        await _safe_answer(cb, "Savollar topilmadi.", show_alert=True)
        return

    await _safe_answer(cb, "Poll Arena boshlanmoqda...")
    asyncio.create_task(
        _launch_poll_sequence(
            bot=cb.bot,
            chat_id=cb.message.chat.id,
            user_id=cb.from_user.id,
            chat_type=cb.message.chat.type,
            title=title,
            questions=selected,
            quiz_kind=kind,
            source_id=source_id,
            replay_cb=f"card:{kind}:{source_id}:{chunk_str}",
            back_cb=back_cb,
        )
    )


@router.callback_query(F.data.startswith("stop:"))
async def cb_stop_quiz(cb: CallbackQuery) -> None:
    chat_id = int(cb.data.split(":")[1])
    if _stop_active_poll(chat_id):
        await _safe_answer(cb, "To‘xtatilmoqda...")
    else:
        await _safe_answer(cb, "Bu poll allaqachon tugagan")


@router.callback_query(F.data == "menu:errors")
async def cb_menu_errors(cb: CallbackQuery) -> None:
    await _safe_answer(cb)
    user, _ = await _ensure_user(cb)
    if cb.message:
        await _send_error_lab(cb.message.chat.id, user["tg_id"], cb.bot)


@router.callback_query(F.data == "err:clear")
async def cb_err_clear(cb: CallbackQuery) -> None:
    user, _ = await _ensure_user(cb)
    cleared = db.clear_all_errors(user["tg_id"])
    await _safe_answer(cb, f"{cleared} ta xato tozalandi")
    await _safe_edit(
        cb,
        "🧹 <b>Xato laboratoriyasi tozalandi!</b>\nSmart mashqni davom ettiring 👇",
        keyboards.error_lab_keyboard(0),
    )


@router.callback_query(F.data == "menu:stats")
async def cb_stats_btn(cb: CallbackQuery) -> None:
    await _safe_answer(cb)
    user, _ = await _ensure_user(cb)
    if cb.message:
        await _send_radar_profile(cb.message.chat.id, user["tg_id"], cb.bot)


@router.callback_query(F.data == "menu:board")
async def cb_board_btn(cb: CallbackQuery) -> None:
    await _safe_answer(cb)
    user, _ = await _ensure_user(cb)
    settings = get_bot_settings()
    access = db.get_access(user)
    limit = access["leaderboard_limit"]
    board = db.get_leaderboard(limit)
    medals = ["🥇", "🥈", "🥉"]
    lines = [
        f"{medals[i] if i < 3 else f'{i + 1}.'} <b>{html.escape(item['first_name'])}</b> — {item['xp']} XP (🔥 {item['streak_days']}k · {item['correct_count']} ✅)"
        for i, item in enumerate(board)
    ]
    kb = keyboards.profile_radar_keyboard(user["tg_id"], settings, False)
    note = ""
    if not access["premium"]:
        note = "\n\n💎 <i>Top 50 reytingni ko‘rish uchun obuna oling.</i>"
        kb = _with_subscribe_row(kb)
    if cb.message:
        await cb.message.answer(
            f"🏆 <b>TOP {limit} REYTING</b>\n\n" + ("\n".join(lines) if lines else "Ma’lumot yo‘q") + note,
            reply_markup=kb,
            parse_mode="HTML",
        )


@router.callback_query(F.data.startswith("idioms:"))
async def cb_idioms_nav(cb: CallbackQuery, state: FSMContext) -> None:
    parts = cb.data.split(":")
    action = parts[1]
    if action == "noop":
        await _safe_answer(cb)
        return
    if action == "search":
        await _safe_answer(cb)
        await state.set_state(CardSearchState.waiting_query)
        if cb.message:
            await cb.message.answer("🔍 Qaysi idiom, phrasal verb yoki so‘zni izlayapsiz? Yozing (masalan: <code>bullet</code>, <code>imply</code>, <code>gloss</code>):", parse_mode="HTML")
        return

    kind = parts[2]
    idx = int(parts[3])
    cards = db.list_english_cards(kind)
    if not cards:
        await _safe_answer(cb, "Kartochka topilmadi", show_alert=True)
        return
    idx = idx % len(cards)
    await _safe_answer(cb)
    await _safe_edit(
        cb,
        _format_english_card(cards[idx]),
        keyboards.idiom_cards_keyboard(kind, idx, len(cards), cards[idx]["term_en"]),
    )


@router.message(CardSearchState.waiting_query, F.text)
async def msg_card_search(message: Message, state: FSMContext) -> None:
    q = (message.text or "").strip()
    if q.startswith("/"):
        await state.clear()
        return
    await state.clear()
    hits = db.search_english_cards(q)
    if not hits:
        await message.answer(f"🔍 «{html.escape(q)}» bo‘yicha kartochka topilmadi.", parse_mode="HTML")
        return
    for item in hits[:3]:
        await message.answer(_format_english_card(item), parse_mode="HTML")


@router.callback_query(F.data == "menu:pdf")
async def cb_menu_pdf(cb: CallbackQuery) -> None:
    await _safe_answer(cb)
    await _ensure_user(cb)
    await _safe_edit(
        cb,
        "📕 <b>PDF KUTUBXONA</b>\nYuklab olmoqchi bo‘lgan to‘plamni tanlang:",
        keyboards.pdf_menu_keyboard(),
    )


@router.callback_query(F.data.startswith("pdf:"))
async def cb_send_pdf(cb: CallbackQuery) -> None:
    await _ensure_user(cb)
    kind = cb.data.split(":")[1]
    await _safe_answer(cb, "PDF tayyorlanmoqda...")
    pdf_path = pdf_gen.generate_study_pdf(kind)
    captions = {
        "idioms_cards": f"💬 <b>{BRAND_DISPLAY_NAME} — Native Idioms, Phrasals &amp; Nuances PDF</b>",
        "vocab": f"📘 <b>{BRAND_DISPLAY_NAME} — IELTS &amp; CEFR Akademik Lug‘at PDF</b>",
        "collocations": f"📗 <b>{BRAND_DISPLAY_NAME} — C1 Collocations &amp; Transformations PDF</b>",
        "grammar": f"📕 <b>{BRAND_DISPLAY_NAME} — CEFR B2–C1 Grammatika PDF</b>",
    }
    if cb.message:
        await cb.message.answer_document(
            FSInputFile(pdf_path),
            caption=captions.get(kind, "📚 O‘quv qo‘llanma"),
            parse_mode="HTML",
        )


# --- Custom Quiz Builder ---


@router.callback_query(F.data == "menu:my_quizzes")
async def cb_my_quizzes(cb: CallbackQuery, state: FSMContext) -> None:
    await _safe_answer(cb)
    await state.clear()
    user, _ = await _ensure_user(cb)
    quizzes = db.list_custom_quizzes(user["tg_id"])
    desc = (
        f"Sizda <b>{len(quizzes)} ta</b> shaxsiy quiz saqlangan."
        if quizzes
        else "Word, Excel, PDF, TXT yoki AI prompt orqali 200 tagacha savoldan shaxsiy quiz yarating!"
    )
    await _safe_edit(cb, f"📝 <b>MENING QUIZLARIM</b>\n\n{desc}", keyboards.my_quizzes_keyboard(quizzes))


@router.callback_query(F.data == "myq:create")
async def cb_myq_create(cb: CallbackQuery, state: FSMContext) -> None:
    await _safe_answer(cb)
    await state.set_state(QuizCreateState.waiting_input)
    await state.update_data(draft_questions=[], draft_source_name="Mening quizim")
    await _safe_edit(
        cb,
        "➕ <b>YANGI QUIZ YARATISH</b>\n\n"
        "📄 <b>Fayl:</b> Word (.docx), Excel (.xlsx), PDF, TXT, CSV tashlang\n"
        "✍️ <b>Matn:</b> savollarni shu chatga yuboring\n"
        "🤖 <b>AI:</b> «AI prompt»ni ChatGPT/Gemini'ga berib natijani tashlang\n\n"
        "<code>1. Savol?\nA) variant 1\nB) variant 2\nJavob: B\nIzoh: tushuntirish</code>",
        keyboards.quiz_creator_keyboard(),
    )


@router.callback_query(F.data == "myq:cancel")
async def cb_myq_cancel(cb: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await _safe_answer(cb, "Bekor qilindi")
    if cb.message:
        with suppress(TelegramBadRequest):
            await cb.message.delete()


@router.callback_query(F.data.startswith("tpl:"))
async def cb_template_action(cb: CallbackQuery) -> None:
    kind = cb.data.split(":")[1]
    if not cb.message:
        await _safe_answer(cb)
        return

    if kind == "ai":
        await _safe_answer(cb, "AI prompt yuborildi")
        await cb.message.answer(
            "🤖 <b>AI PROMPT (Nusxalab ChatGPT / Gemini’ga yuboring):</b>\n\n"
            f"<code>{html.escape(quiz_parser.AI_QUIZ_PROMPT)}</code>",
            parse_mode="HTML",
        )
        return
    if kind == "guide":
        await _safe_answer(cb)
        await cb.message.answer(
            "📖 <b>FORMAT QOIDALARI</b>\n\n"
            "• <b>Word:</b> <code>1. ...</code> + <code>A) ...</code> + <code>Javob: B</code> (yoki Bold / Highlight / *)\n"
            "• <b>Excel / CSV:</b> <code>Savol | A | B | C | D | Javob | Izoh</code>\n"
            "Fayl yoki matn yuborsangiz bot darhol saqlaydi!",
            parse_mode="HTML",
        )
        return

    await _safe_answer(cb, "Shablon tayyorlanmoqda...")
    builders = {
        "docx": (quiz_parser.build_docx_template, "📄 Word shablon (.docx)"),
        "xlsx": (quiz_parser.build_xlsx_template, "📊 Excel shablon (.xlsx)"),
        "txt": (quiz_parser.build_txt_template, "📝 TXT shablon (.txt)"),
        "pdf": (quiz_parser.build_pdf_template, "📕 PDF shablon (.pdf)"),
    }
    builder, caption = builders[kind]
    await cb.message.answer_document(FSInputFile(builder()), caption=caption)


@router.message(QuizCreateState.waiting_input, F.document)
async def msg_custom_quiz_file(message: Message, state: FSMContext) -> None:
    doc = message.document
    if not doc:
        return
    filename = doc.file_name or "quiz.txt"
    if (doc.file_size or 0) > 8 * 1024 * 1024:
        await message.answer("⚠️ Fayl hajmi 8 MB dan oshmasligi kerak.")
        return

    buf = io.BytesIO()
    await message.bot.download(doc, destination=buf)
    raw_bytes = buf.getvalue()
    parsed = quiz_parser.parse_quiz_bytes(filename, raw_bytes)
    if not parsed and filename.lower().endswith(".pdf"):
        from pypdf import PdfReader
        from .ai_service import generate_quiz_from_plain_text_ai

        with suppress(Exception):
            reader = PdfReader(io.BytesIO(raw_bytes))
            extracted = "\n".join(page.extract_text() or "" for page in reader.pages[:10])
            parsed = await generate_quiz_from_plain_text_ai(extracted, count=5)

    if not parsed:
        await message.answer("❌ Fayldan savol topilmadi. Shablonni yuklab tekshiring.", reply_markup=keyboards.quiz_creator_keyboard())
        return

    data = await state.get_data()
    combined = (list(data.get("draft_questions", [])) + parsed)[:200]
    default_title = Path(filename).stem[:50] or "Fayldan quiz"
    await state.update_data(draft_questions=combined, draft_source_name=default_title)
    await message.answer(
        f"✅ <b>{html.escape(filename)}</b> faylidan <b>{len(parsed)} ta</b> savol topildi (Jami: <b>{len(combined)} ta</b>).",
        reply_markup=keyboards.save_draft_keyboard(len(combined)),
        parse_mode="HTML",
    )


@router.message(QuizCreateState.waiting_input, F.text)
async def msg_custom_quiz_text(message: Message, state: FSMContext) -> None:
    raw = (message.text or "").strip()
    if raw.startswith("/"):
        return
    parsed = quiz_parser.parse_quiz_from_text(raw)
    if not parsed:
        await message.answer("⚠️ Savol topilmadi. Namuna: <code>1. ...\\nA) ...\\nB) ...\\nJavob: B</code>", parse_mode="HTML")
        return

    data = await state.get_data()
    combined = (list(data.get("draft_questions", [])) + parsed)[:200]
    await state.update_data(draft_questions=combined)
    await message.answer(
        f"✅ <b>{len(parsed)} ta</b> savol qo‘shildi (Jami: <b>{len(combined)} ta</b>).",
        reply_markup=keyboards.save_draft_keyboard(len(combined)),
        parse_mode="HTML",
    )


@router.callback_query(F.data == "myq:save_draft")
async def cb_myq_save_prompt(cb: CallbackQuery, state: FSMContext) -> None:
    data = await state.get_data()
    if not data.get("draft_questions"):
        await _safe_answer(cb, "Savollar yo‘q!", show_alert=True)
        return
    await _safe_answer(cb)
    await state.set_state(QuizCreateState.waiting_title)
    default_name = data.get("draft_source_name", "Mening quizim")
    if cb.message:
        await cb.message.answer(
            f"✏️ Quizingiz nomini yozing (yoki <code>{html.escape(default_name)}</code> uchun <b>.</b> bosing):",
            parse_mode="HTML",
        )


@router.message(QuizCreateState.waiting_title, F.text)
async def msg_custom_quiz_title(message: Message, state: FSMContext) -> None:
    user, _ = await _ensure_user(message)
    data = await state.get_data()
    draft = data.get("draft_questions", [])
    raw_title = (message.text or "").strip()
    title = data.get("draft_source_name", "Mening quizim") if raw_title == "." else raw_title[:60]
    if not draft:
        await state.clear()
        return

    quiz_id = db.save_custom_quiz(user["tg_id"], title, draft)
    await state.clear()
    await message.answer(
        f"🎉 <b>«{html.escape(title)}»</b> saqlandi (<b>{len(draft)} ta savol</b>)!",
        reply_markup=keyboards.chunks_keyboard("custom", quiz_id, len(draft), "menu:my_quizzes"),
        parse_mode="HTML",
    )


@router.callback_query(F.data.startswith("myq:view:"))
async def cb_myq_view(cb: CallbackQuery) -> None:
    quiz_id = int(cb.data.split(":")[2])
    qz, qs = db.get_custom_quiz_with_questions(quiz_id)
    if not qz or (qz["owner_tg_id"] != cb.from_user.id and not db.is_admin(cb.from_user.id)):
        await _safe_answer(cb, "Topilmadi", show_alert=True)
        return
    await _safe_answer(cb)
    await _safe_edit(
        cb,
        f"📝 <b>{html.escape(qz['title'])}</b> — <b>{len(qs)} ta savol</b>",
        keyboards.chunks_keyboard("custom", quiz_id, len(qs), "menu:my_quizzes"),
    )


@router.callback_query(F.data.startswith("myq:del:"))
async def cb_myq_delete(cb: CallbackQuery) -> None:
    quiz_id = int(cb.data.split(":")[2])
    user, _ = await _ensure_user(cb)
    db.delete_custom_quiz(quiz_id, user["tg_id"])
    quizzes = db.list_custom_quizzes(user["tg_id"])
    await _safe_answer(cb, "O‘chirildi")
    await _safe_edit(
        cb,
        f"🗑 O‘chirildi. Qoldi: <b>{len(quizzes)} ta</b>.",
        keyboards.my_quizzes_keyboard(quizzes),
    )


# --- Native Poll Answer Tracker ---


@router.poll_answer()
async def on_poll_answer(poll_answer: PollAnswer) -> None:
    if not poll_answer.user or not poll_answer.option_ids:
        return
    chosen = poll_answer.option_ids[0]
    res = db.record_poll_answer(
        poll_id=poll_answer.poll_id,
        tg_id=poll_answer.user.id,
        username=poll_answer.user.username,
        first_name=poll_answer.user.first_name,
        chosen_option=chosen,
    )
    wait_entry = _ACTIVE_POLL_WAITS.get(poll_answer.poll_id)
    if wait_entry:
        ev, tracker = wait_entry
        if res:
            tracker["answered"] += 1
            if res["is_correct"]:
                tracker["correct"] += 1
            else:
                tracker["wrong_topics"].append(res["topic_label"])
            tracker["xp"] += res["xp_gain"]
        ev.set()


# --- Command Menu & Bot Profile Setup ---


BOT_COMMANDS = [
    BotCommand(command="start", description="Menyu"),
    BotCommand(command="smart", description="Mashq"),
    BotCommand(command="daily", description="Kunlik test"),
    BotCommand(command="test20", description="Daraja testi"),
    BotCommand(command="modules", description="Darslar"),
    BotCommand(command="errors", description="Xatolar"),
    BotCommand(command="vocab", description="Lug'at"),
    BotCommand(command="word", description="So'z talaffuzi"),
    BotCommand(command="idioms", description="Idiomlar"),
    BotCommand(command="pdf", description="PDF kitoblar"),
    BotCommand(command="myquiz", description="O'z testingiz"),
    BotCommand(command="ai", description="AI Ustoz"),
    BotCommand(command="status", description="Profil"),
    BotCommand(command="obuna", description="VIP olish"),
    BotCommand(command="stop", description="Pollni to'xtatish"),
    BotCommand(command="help", description="Yordam"),
]


async def setup_bot_profile(bot: Bot, _settings: BotSettings) -> None:
    await bot.set_my_commands(BOT_COMMANDS)
    with suppress(Exception):
        me = await bot.get_me()
        if me.first_name != BRAND_DISPLAY_NAME:
            await bot.set_my_name(name=BRAND_DISPLAY_NAME)
    with suppress(Exception):
        await bot.set_my_short_description(
            f"{BRAND_DISPLAY_NAME} — General English A1–C1, Listening, MP3 Talaffuz va AI Test Studiyasi."
        )
    with suppress(Exception):
        if _settings.is_https_web:
            await bot.set_chat_menu_button(
                menu_button=MenuButtonWebApp(
                    text="🚀 Mini App",
                    web_app=WebAppInfo(url=f"{_settings.public_web_url}/miniapp"),
                )
            )
        else:
            await bot.set_chat_menu_button(menu_button=MenuButtonCommands())


def create_bot_and_dispatcher(settings: BotSettings | None = None) -> tuple[Bot, Dispatcher]:
    cfg = settings or get_bot_settings()
    if not cfg.token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN .env faylida topilmadi")
    bot = Bot(token=cfg.token)
    dp = Dispatcher()
    dp.include_router(router)
    return bot, dp





async def inactivity_nudge_worker(bot: Bot) -> None:
    """One gentle reminder per idle stretch (3h+ idle, daytime in Tashkent only)."""
    import random

    settings = get_bot_settings()
    miniapp_url = f"{settings.public_web_url}/miniapp" if settings.is_https_web else None
    while True:
        try:
            await asyncio.sleep(60)
            # No reminders at night in Tashkent (people were woken at 2-3 am).
            local_hour = datetime.now(db.TASHKENT_TZ).hour
            if not 9 <= local_hour < 21:
                continue
            users = db.list_inactive_users_for_nudge(idle_minutes=180, cooldown_hours=3)
            for u in users:
                msg = texts.render(
                    random.choice(texts.variants("nudges")),
                    name=u.get("first_name") or "Do'stim",
                    xp=int(u.get("xp") or 0),
                )
                with suppress(Exception):
                    await bot.send_message(
                        u["tg_id"],
                        msg,
                        reply_markup=keyboards.welcome_inline_keyboard(miniapp_url=miniapp_url, subscribe_url=settings.subscribe_url),
                        parse_mode="HTML",
                    )
                db.mark_user_nudged(u["tg_id"])
        except asyncio.CancelledError:
            break
        except Exception:
            logger.debug("Inactivity nudge cycle error", exc_info=True)


def _main_kb(message: Message, miniapp_url: str | None):
    """Bottom menu; Pro (VIP) subscribers get the crowned, coloured version."""
    vip = False
    if message.from_user:
        with suppress(Exception):
            vip = bool(db.get_access(message.from_user.id)["premium"])
    return keyboards.main_reply_keyboard(miniapp_url=miniapp_url, vip=vip)


async def apply_vip_chat_look(bot: Any, tg_id: int, vip: bool) -> None:
    """Change what the bot CAN change in a student's chat: the menu button and bottom menu."""
    url = _miniapp_url()
    with suppress(Exception):
        if vip and url:
            await bot.set_chat_menu_button(
                chat_id=tg_id, menu_button=MenuButtonWebApp(text="👑 VIP App", web_app=WebAppInfo(url=url))
            )
        else:
            await bot.set_chat_menu_button(chat_id=tg_id, menu_button=MenuButtonDefault())


def _miniapp_url() -> str | None:
    settings = get_bot_settings()
    return f"{settings.public_web_url}/miniapp" if settings.is_https_web else None


async def notify_vip_change(bot: Any, tg_id: int, unlocked: bool) -> None:
    """Tell the student their VIP was switched on/off (with the VIP background button)."""
    await apply_vip_chat_look(bot, tg_id, unlocked)
    with suppress(Exception):
        if unlocked:
            await bot.send_message(
                tg_id, texts.html_text("vip_granted"), parse_mode="HTML",
                reply_markup=keyboards.vip_keyboard(_miniapp_url()),
            )
        else:
            await bot.send_message(
                tg_id, texts.html_text("vip_removed"), parse_mode="HTML",
                reply_markup=keyboards.subscribe_keyboard(get_bot_settings().subscribe_url),
            )


def _section_grant_keyboard(tg_id: int) -> InlineKeyboardMarkup:
    owned = db.user_categories(tg_id)
    rows = [
        [InlineKeyboardButton(
            text=("✅ " if c["id"] in owned else "▫️ ") + c["title"],
            callback_data=f"gcat:{tg_id}:{c['id']}",
        )]
        for c in db.list_bot_categories()
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)


@router.message(Command("bolim"))
async def cmd_grant_section(message: Message) -> None:
    """Admin: open one section (the 49 000 so'm option) for a student."""
    if not message.from_user or not db.is_admin(message.from_user.id):
        return
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2 or not parts[1].strip().isdigit():
        await message.answer("Foydalanish: <code>/bolim 123456789</code>", parse_mode="HTML")
        return
    target = int(parts[1].strip())
    if not db.get_tg_user(target):
        await message.answer("❌ Bunday foydalanuvchi topilmadi. U avval botga /start bosgan bo‘lishi kerak.")
        return
    await message.answer(
        f"<code>{target}</code> uchun qaysi bo‘limni ochay? (✅ — ochiq, bosib yoqing/o‘chiring)",
        parse_mode="HTML",
        reply_markup=_section_grant_keyboard(target),
    )


@router.callback_query(F.data.startswith("gcat:"))
async def cb_grant_section(cb: CallbackQuery) -> None:
    if not cb.from_user or not db.is_admin(cb.from_user.id):
        await _safe_answer(cb, "Faqat admin uchun", show_alert=True)
        return
    _, tg_s, cat_s = (cb.data or "").split(":")
    target, cat_id = int(tg_s), int(cat_s)
    turn_on = cat_id not in db.user_categories(target)
    db.set_category_access(target, cat_id, turn_on)
    cat = db.get_bot_category(cat_id) or {"title": "?"}
    await _safe_answer(cb, ("✅ Ochildi: " if turn_on else "🚫 Yopildi: ") + cat["title"])
    with suppress(Exception):
        await cb.message.edit_reply_markup(reply_markup=_section_grant_keyboard(target))
    if turn_on:
        with suppress(Exception):
            await cb.bot.send_message(
                target,
                f"🎉 <b>{html.escape(cat['title'])}</b> bo‘limi sizga ochildi! "
                "🎓 Darslar tugmasini bosib boshlang.",
                parse_mode="HTML",
            )


@router.message(Command("vip", "unvip"))
async def cmd_vip(message: Message) -> None:
    if not message.from_user or not db.is_admin(message.from_user.id):
        return
    parts = (message.text or "").split(maxsplit=1)
    unlocked = not (message.text or "").lstrip("/").lower().startswith("unvip")
    cmd = "/vip" if unlocked else "/unvip"
    if len(parts) < 2 or not parts[1].strip().lstrip("-").isdigit():
        await message.answer(f"Foydalanish: <code>{cmd} 123456789</code>", parse_mode="HTML")
        return
    target_id = int(parts[1].strip())
    if not db.set_user_vip(target_id, unlocked=unlocked):
        await message.answer("❌ Bunday foydalanuvchi topilmadi. U avval botga /start bosgan bo‘lishi kerak.")
        return
    if unlocked:
        await message.answer(f"✅ <code>{target_id}</code> uchun VIP obuna ochildi.", parse_mode="HTML")
    else:
        await message.answer(f"🚫 <code>{target_id}</code> uchun VIP obuna o‘chirildi.", parse_mode="HTML")
    await notify_vip_change(message.bot, target_id, unlocked)



async def _answer_with_ai(message: Message, state: FSMContext, question: str) -> None:
    from .ai_service import ask_english_tutor

    user_id = message.from_user.id if message.from_user else message.chat.id
    if not db.get_access(user_id)["full_access"]:
        await state.clear()
        await _send_paywall(message)
        return
    allowed, left = db.take_ai_question(user_id)
    if not allowed:
        await message.answer(
            f"⏳ Bugungi {db.ai_daily_limit()} ta AI savol limiti tugadi. Ertaga yana so‘rashingiz mumkin.\n"
            "Hozircha mashqlar va lug‘at bo‘limlaridan foydalaning 👇",
            reply_markup=keyboards.ai_tutor_keyboard(),
        )
        return

    with suppress(Exception):
        await message.bot.send_chat_action(message.chat.id, "typing")
    data = await state.get_data()
    history: list[dict[str, str]] = list(data.get("ai_history") or [])
    reply = await ask_english_tutor(question, history)
    if not reply.ok:
        db.refund_ai_question(user_id)
    else:
        history += [{"role": "user", "text": question[:800]}, {"role": "model", "text": reply.raw[:2000]}]
        await state.update_data(ai_history=history[-6:])

    footer = ""
    if reply.ok and 0 <= left <= 5:
        footer = f"\n\n<i>Bugun yana {left} ta savol berishingiz mumkin.</i>"
    try:
        await message.answer(reply.html + footer, parse_mode="HTML", reply_markup=keyboards.ai_tutor_keyboard())
    except TelegramBadRequest:
        # malformed markup from the model: send it as plain text instead of failing silently
        await message.answer(reply.raw or "🤖 Javobni ko‘rsatib bo‘lmadi.", reply_markup=keyboards.ai_tutor_keyboard())


@router.message(Command("ai"))
@router.message(texts.MenuButton("btn_ai"))
async def cmd_ai(message: Message, state: FSMContext) -> None:
    """Enter AI tutor mode; "/ai question" also answers right away."""
    await state.clear()
    user, _ = await _ensure_user(message)
    if not db.get_access(user)["full_access"]:
        await _send_paywall(message)
        return
    await state.set_state(AiTutorState.chatting)
    parts = (message.text or "").split(maxsplit=1)
    question = parts[1].strip() if parts[0].startswith("/") and len(parts) > 1 else ""
    if question:
        await _answer_with_ai(message, state, question)
        return
    await message.answer(texts.html_text("ai_intro"), parse_mode="HTML", reply_markup=keyboards.ai_tutor_keyboard())


@router.callback_query(F.data == "ai:stop")
async def cb_ai_stop(cb: CallbackQuery, state: FSMContext) -> None:
    await state.clear()
    await _safe_answer(cb, "AI suhbati tugadi")
    if cb.message:
        await cb.message.answer("✅ AI suhbati tugadi. Menyudan bo‘lim tanlang 👇")


@router.message(AiTutorState.chatting, F.text)
async def msg_ai_tutor(message: Message, state: FSMContext) -> None:
    await _answer_with_ai(message, state, message.text or "")


@router.message(F.document)
async def msg_direct_document_to_quiz(message: Message, state: FSMContext) -> None:
    """Allow dropping a PDF/Word/Excel/TXT anywhere in chat to create a quiz immediately."""
    if not message.document:
        return
    await state.update_data(draft_questions=[], draft_source_name="Fayldan quiz")
    await msg_custom_quiz_file(message, state)


@router.message(F.text, F.chat.type == "private")
async def msg_unhandled_text(message: Message, state: FSMContext) -> None:
    """Answer text no other handler took, instead of staying silent."""
    settings = get_bot_settings()
    miniapp_url = f"{settings.public_web_url}/miniapp" if settings.is_https_web else None
    await message.answer(
        texts.html_text("unknown"),
        reply_markup=_main_kb(message, miniapp_url),
        parse_mode="HTML",
    )
