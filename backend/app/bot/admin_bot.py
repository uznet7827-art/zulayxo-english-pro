from __future__ import annotations

import os
from contextlib import suppress

from aiogram import Bot, Dispatcher, Router
from aiogram import F
from aiogram.filters import CommandStart
from aiogram.types import (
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
        "asosiy bot va o‘quvchi ilovasida <b>darhol</b> chiqadi!"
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


async def setup_admin_bot_profile(bot: Bot) -> None:
    settings = get_bot_settings()
    with suppress(Exception):
        await bot.set_my_name(name="Zulayho Admin Studio")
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
