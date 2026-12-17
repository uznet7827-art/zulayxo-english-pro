from __future__ import annotations

import asyncio
import io
import json
import logging
import os
import re
from contextlib import suppress
from pathlib import Path
from typing import Any

from aiogram import Bot, Dispatcher, Router
from aiogram import F
from aiogram.filters import Command, CommandStart
from aiogram.types import (
    CallbackQuery,
    FSInputFile,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    MenuButtonWebApp,
    Message,
    ReplyKeyboardMarkup,
    WebAppInfo,
)

from . import db
from .config import get_bot_settings
from .db import db_session
from .quiz_parser import AI_QUIZ_PROMPT, build_pdf_template, parse_quiz_bytes

logger = logging.getLogger(__name__)

admin_router = Router()
OPEN_PANEL_TEXT = "👑 Admin Studiyani ochish"


def admin_panel_keyboard(admin_url: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="👑 Admin Studio (Mini App)", web_app=WebAppInfo(url=admin_url))]]
    )


@admin_router.message(CommandStart())
async def admin_cmd_start(message: Message) -> None:
    if not message.from_user:
        return
    settings = get_bot_settings()
    if message.from_user.id not in settings.admin_chat_ids:
        await message.answer("⛔ Bu bot faqat Zulayho Teaches English adminlari uchun.")
        return

    admin_url = f"{settings.public_web_url}/admin-app"
    ov = db.get_admin_overview()
    text = (
        "👑 <b>Zulayho Teaches English · Admin Studio</b>\n\n"
        f"👥 O‘quvchilar: <b>{ov['tg_users']}</b>\n"
        f"📚 Savollar bazasi: <b>{ov['bot_questions']} ta</b>\n"
        f"🎯 Jami javoblar: <b>{ov['polls_answered']} ta</b>\n\n"
        "Pastdagi tugma orqali <b>Admin Mini App</b> ni oching — qo‘shgan har bir dars, qoida, PDF va savolingiz "
        "asosiy bot va o‘quvchi ilovasida <b>darhol</b> chiqadi!\n\n"
        "📄 <b>Savollar to‘plamini fayl qilib shu yerga tashlang</b> (PDF, Word, Excel yoki TXT) — "
        "bot savollarni o‘qib, siz tanlagan bo‘limga yangi dars qilib qo‘shadi. Namuna: /namuna"
    )

    if settings.is_https_web:
        kb = admin_panel_keyboard(admin_url)
        # A reply-keyboard web_app button opens the panel without Telegram
        # identity, so the panel answered 401. This button is plain text and the
        # bot replies with an inline web_app button, which carries identity.
        rkb = ReplyKeyboardMarkup(
            keyboard=[[KeyboardButton(text=OPEN_PANEL_TEXT)]],
            resize_keyboard=True,
        )
        await message.answer("Admin menyusi faol 👇", reply_markup=rkb)
        await message.answer(text, reply_markup=kb, parse_mode="HTML")
    else:
        await message.answer(
            text + f"\n\n🌐 Lokal Admin Panel: {admin_url}",
            parse_mode="HTML",
        )


@admin_router.message(F.text == OPEN_PANEL_TEXT)
async def admin_open_panel(message: Message) -> None:
    settings = get_bot_settings()
    if not message.from_user or message.from_user.id not in settings.admin_chat_ids:
        await message.answer("⛔ Bu bot faqat Zulayho Teaches English adminlari uchun.")
        return
    if not settings.is_https_web:
        await message.answer(f"Admin panel: {settings.public_web_url}/admin-app")
        return
    await message.answer(
        "Admin Studio'ni quyidagi tugma orqali oching 👇",
        reply_markup=admin_panel_keyboard(f"{settings.public_web_url}/admin-app"),
    )


# ---------------------------------------------------------------------------
# Question sets sent as files (PDF / Word / Excel / TXT / CSV)
# ---------------------------------------------------------------------------

QUIZ_FILE_EXTS = {".pdf", ".docx", ".xlsx", ".xlsm", ".csv", ".txt"}
MAX_FILE_BYTES = 20 * 1024 * 1024  # Bot API download limit
QUESTIONS_PER_UNIT = 50
_pending_imports: dict[int, dict[str, Any]] = {}

FORMAT_HELP = (
    "Faylda savollar shu ko‘rinishda bo‘lsin:\n\n"
    "<code>1. Savol matni ___ ?\n"
    "A) birinchi variant\n"
    "B) ikkinchi variant\n"
    "C) uchinchi variant\n"
    "D) to‘rtinchi variant\n"
    "Javob: B\n"
    "Izoh: qisqa izoh (ixtiyoriy)</code>\n\n"
    "To‘g‘ri javobni <code>Javob: B</code> qatori yoki variant oldiga <code>*</code> qo‘yib belgilang. "
    "Word faylda to‘g‘ri variantni <b>qalin</b> qilsangiz ham bo‘ladi."
)


def _is_admin(message_or_cb: Message | CallbackQuery) -> bool:
    user = message_or_cb.from_user
    return bool(user and user.id in get_bot_settings().admin_chat_ids)


def _title_from_filename(filename: str) -> str:
    stem = Path(filename).stem
    stem = re.sub(r"[_\-]+", " ", stem)
    stem = re.sub(r"\s+", " ", stem).strip()
    return (stem or "Yangi savollar to‘plami")[:60]


def _categories_keyboard() -> InlineKeyboardMarkup:
    rows = [
        [InlineKeyboardButton(text=f"📂 {c['title']} ({c['q_count']})", callback_data=f"imp:cat:{c['id']}")]
        for c in db.list_bot_categories()
    ]
    rows.append([InlineKeyboardButton(text="❌ Bekor qilish", callback_data="imp:cancel", style="danger")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def _access_keyboard(cat_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🆓 Bepul (hammaga)", callback_data=f"imp:save:{cat_id}:1", style="success"),
                InlineKeyboardButton(text="💎 Premium (VIP)", callback_data=f"imp:save:{cat_id}:0", style="primary"),
            ],
            [InlineKeyboardButton(text="❌ Bekor qilish", callback_data="imp:cancel", style="danger")],
        ]
    )


def save_imported_questions(
    cat_id: int, title: str, questions: list[dict[str, Any]], is_free: bool
) -> list[dict[str, Any]]:
    """Add the questions to a category as new lessons of up to 50 questions each."""
    created: list[dict[str, Any]] = []
    chunks = [questions[i : i + QUESTIONS_PER_UNIT] for i in range(0, len(questions), QUESTIONS_PER_UNIT)]
    with db_session() as conn:
        if not conn.execute("SELECT 1 FROM bot_categories WHERE id = ?", (cat_id,)).fetchone():
            raise ValueError("Bo‘lim topilmadi.")
        next_no = conn.execute(
            "SELECT COALESCE(MAX(unit_number), 0) + 1 FROM bot_units WHERE category_id = ?", (cat_id,)
        ).fetchone()[0]
        for part, chunk in enumerate(chunks, start=1):
            unit_title = title if len(chunks) == 1 else f"{title} ({part}-qism)"
            cur = conn.execute(
                "INSERT INTO bot_units (category_id, unit_number, title, is_free, rule_uz) VALUES (?, ?, ?, ?, ?)",
                (cat_id, next_no, unit_title[:80], 1 if is_free else 0, ""),
            )
            unit_id = cur.lastrowid
            for q in chunk:
                conn.execute(
                    "INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (
                        unit_id,
                        q["prompt"][:295],
                        json.dumps(q["options"][:4], ensure_ascii=False),
                        int(q["correct_index"]),
                        (q.get("explanation") or "")[:240],
                    ),
                )
            created.append({"unit_id": unit_id, "unit_number": next_no, "title": unit_title, "count": len(chunk)})
            next_no += 1
    return created


async def _read_questions(filename: str, raw: bytes) -> tuple[list[dict[str, Any]], bool]:
    """Parse the file; for a PDF without the A/B/C/D format, let the AI write questions."""
    questions = await asyncio.to_thread(parse_quiz_bytes, filename, raw)
    if questions or not filename.lower().endswith(".pdf"):
        return questions, False
    try:
        from pypdf import PdfReader

        from .ai_service import generate_quiz_from_plain_text_ai

        reader = PdfReader(io.BytesIO(raw))
        text = "\n".join(page.extract_text() or "" for page in reader.pages[:10]).strip()
        if len(text) < 200:
            return [], False
        return await generate_quiz_from_plain_text_ai(text, count=10), True
    except Exception:
        logger.warning("AI fallback for PDF import failed", exc_info=True)
        return [], False


@admin_router.message(Command("namuna"))
async def admin_send_template(message: Message) -> None:
    if not _is_admin(message):
        return
    with suppress(Exception):
        path = await asyncio.to_thread(build_pdf_template)
        await message.answer_document(FSInputFile(path), caption="📄 Namuna fayl: shu ko‘rinishda tayyorlang.")
    await message.answer(FORMAT_HELP, parse_mode="HTML")
    await message.answer(
        "🤖 Savollarni ChatGPT/Gemini'da tayyorlatmoqchi bo‘lsangiz, shu so‘rovni nusxalang:\n\n"
        f"<code>{AI_QUIZ_PROMPT}</code>",
        parse_mode="HTML",
    )


@admin_router.message(F.document)
async def admin_receive_quiz_file(message: Message) -> None:
    if not _is_admin(message):
        await message.answer("⛔ Bu bot faqat Zulayho Teaches English adminlari uchun.")
        return
    doc = message.document
    filename = doc.file_name or "savollar.pdf"
    if Path(filename).suffix.lower() not in QUIZ_FILE_EXTS:
        await message.answer("Bu fayl turi qo‘llab-quvvatlanmaydi. PDF, Word (.docx), Excel (.xlsx), CSV yoki TXT yuboring.")
        return
    if doc.file_size and doc.file_size > MAX_FILE_BYTES:
        await message.answer("Fayl juda katta (20 MB dan oshmasin).")
        return

    wait = await message.answer("⏳ Fayl o‘qilmoqda...")
    try:
        buf = await message.bot.download(doc)
        raw = buf.read() if buf else b""
        questions, by_ai = await _read_questions(filename, raw)
    except Exception:
        logger.warning("Quiz file import failed", exc_info=True)
        questions, by_ai = [], False
    with suppress(Exception):
        await wait.delete()

    if not questions:
        await message.answer(
            "❌ Fayldan savol topilmadi.\n\n" + FORMAT_HELP + "\n\nNamuna fayl olish uchun: /namuna",
            parse_mode="HTML",
        )
        return

    _pending_imports[message.from_user.id] = {"questions": questions, "title": _title_from_filename(filename)}
    first = questions[0]
    letters = "ABCD"
    preview = "\n".join(
        f"{'✅' if i == first['correct_index'] else '▫️'} {letters[i]}) {db_escape(o)}"
        for i, o in enumerate(first["options"])
    )
    note = "\n🤖 Faylda tayyor test yo‘q edi, savollarni AI matndan tuzdi — tekshirib oling." if by_ai else ""
    parts = (len(questions) + QUESTIONS_PER_UNIT - 1) // QUESTIONS_PER_UNIT
    split_note = f"\n📦 {parts} ta darsga bo‘linadi (har birida {QUESTIONS_PER_UNIT} tagacha savol)." if parts > 1 else ""
    await message.answer(
        f"✅ <b>{len(questions)} ta savol</b> topildi: «{db_escape(_title_from_filename(filename))}»{note}{split_note}\n\n"
        f"<b>1-savol:</b> {db_escape(first['prompt'])}\n{preview}\n\n"
        "Qaysi bo‘limga qo‘shay? 👇",
        parse_mode="HTML",
        reply_markup=_categories_keyboard(),
    )


def db_escape(text: str) -> str:
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


@admin_router.callback_query(F.data.startswith("imp:"))
async def admin_import_callback(callback: CallbackQuery) -> None:
    if not _is_admin(callback):
        await callback.answer("Faqat adminlar uchun", show_alert=True)
        return
    parts = (callback.data or "").split(":")
    uid = callback.from_user.id
    pending = _pending_imports.get(uid)
    if parts[1] == "cancel":
        _pending_imports.pop(uid, None)
        await callback.message.edit_text("❌ Bekor qilindi. Savollar qo‘shilmadi.")
        await callback.answer()
        return
    if not pending:
        await callback.answer("Bu fayl eskirgan. Faylni qaytadan yuboring.", show_alert=True)
        return
    if parts[1] == "cat":
        cat = db.get_bot_category(int(parts[2]))
        if not cat:
            await callback.answer("Bo‘lim topilmadi", show_alert=True)
            return
        await callback.message.edit_text(
            f"📂 Bo‘lim: <b>{db_escape(cat['title'])}</b>\n\nBu savollar kim uchun ochiq bo‘lsin?",
            parse_mode="HTML",
            reply_markup=_access_keyboard(cat["id"]),
        )
        await callback.answer()
        return
    if parts[1] == "save":
        cat_id, is_free = int(parts[2]), parts[3] == "1"
        try:
            created = await asyncio.to_thread(
                save_imported_questions, cat_id, pending["title"], pending["questions"], is_free
            )
        except Exception as exc:
            await callback.answer(f"Xato: {exc}", show_alert=True)
            return
        _pending_imports.pop(uid, None)
        cat = db.get_bot_category(cat_id) or {"title": "?"}
        lines = "\n".join(f"• {c['unit_number']}-dars: {db_escape(c['title'])} — {c['count']} ta savol" for c in created)
        await callback.message.edit_text(
            f"🎉 <b>Qo‘shildi!</b> Bo‘lim: <b>{db_escape(cat['title'])}</b> · "
            f"{'🆓 Bepul' if is_free else '💎 Premium'}\n\n{lines}\n\n"
            "Savollar asosiy botda va Mini App'da darhol chiqadi. Tahrirlash yoki o‘chirish: Admin Studio → Darslar.",
            parse_mode="HTML",
        )
        await callback.answer("Saqlandi ✅")


async def setup_admin_bot_profile(bot: Bot) -> None:
    settings = get_bot_settings()
    with suppress(Exception):
        await bot.set_my_name(name="Zulayho Admin Studio")
    with suppress(Exception):
        from aiogram.types import BotCommand

        await bot.set_my_commands(
            [
                BotCommand(command="start", description="Admin panel va statistika"),
                BotCommand(command="namuna", description="Savollar fayli namunasi (PDF)"),
            ]
        )
    if settings.is_https_web:
        with suppress(Exception):
            await bot.set_chat_menu_button(
                menu_button=MenuButtonWebApp(
                    text="👑 Admin App",
                    web_app=WebAppInfo(url=f"{settings.public_web_url}/admin-app"),
                )
            )


def create_admin_bot_and_dispatcher() -> tuple[Bot, Dispatcher] | None:
    token = os.environ.get("ADMIN_BOT_TOKEN", "").strip()
    if not token:
        return None
    bot = Bot(token=token)
    dp = Dispatcher()
    admin_router._parent_router = None
    dp.include_router(admin_router)
    return bot, dp
