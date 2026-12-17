from __future__ import annotations

from typing import Any
from urllib.parse import quote

from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    WebAppInfo,
)

from . import texts
from .config import BotSettings


# Default labels; the live labels come from texts (editable in the Admin Studio).
MINIAPP_REPLY_TEXT = texts.DEFS["btn_miniapp"].default
AI_TUTOR_TEXT = texts.DEFS["btn_ai"].default


def miniapp_open_keyboard(miniapp_url: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="🚀 Mini App'ni ochish", web_app=WebAppInfo(url=miniapp_url))]]
    )


def ai_tutor_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="❌ AI suhbatini tugatish", callback_data="ai:stop", style="danger")]]
    )


def subscribe_keyboard(url: str) -> InlineKeyboardMarkup:
    """Opens the subscription contact directly (t.me link)."""
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text=texts.label("wbtn_subscribe"), url=url, style="success")]]
    )


# Telegram wallpaper link (freeform gold gradient). Bots cannot set a chat's
# background themselves; this link opens Telegram's own preview with "Apply".
VIP_WALLPAPER_URL = "https://t.me/bg/FFD86B~F59E0B~F472B6~8B5CF6"


def vip_keyboard(miniapp_url: str | None = None) -> InlineKeyboardMarkup:
    rows = [[InlineKeyboardButton(text="🎨 VIP chat fonini qo‘yish", url=VIP_WALLPAPER_URL, style="success")]]
    if miniapp_url and miniapp_url.lower().startswith("https://"):
        rows.append([InlineKeyboardButton(text="👑 VIP Mini App", web_app=WebAppInfo(url=miniapp_url), style="primary")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def main_reply_keyboard(miniapp_url: str | None = None, vip: bool = False) -> ReplyKeyboardMarkup:
    """Bottom menu. Labels are editable in the Admin Studio (texts.btn_*).

    Pro (VIP) subscribers get their own look: crowned labels and coloured buttons.
    """

    def btn(key: str, style: str | None = None, vip_style: str | None = None) -> KeyboardButton:
        text = texts.label(key)
        st = style
        if vip:
            text = texts.VIP_PREFIX + text
            st = vip_style
        return KeyboardButton(text=text, style=st) if st else KeyboardButton(text=text)

    rows: list[list[KeyboardButton]] = []
    if miniapp_url and miniapp_url.lower().startswith("https://"):
        # A reply-keyboard web_app button opens the Mini App WITHOUT the user's
        # Telegram identity (initData is empty), so the app showed "Mehmon
        # O'quvchi". This is a plain text button; the bot answers it with an
        # inline web_app button, which does pass the user's identity.
        rows.append([btn("btn_miniapp", "primary", "success")])
    rows.extend([
        [btn("btn_smart", None, "primary"), btn("btn_ai", "primary", "success")],
        [btn("btn_academy", None, "primary"), btn("btn_errors", None, "primary")],
        [btn("btn_vocab", None, "primary"), btn("btn_profile", None, "primary")],
    ])
    if vip:
        rows.append([KeyboardButton(text=texts.VIP_PREFIX + "VIP obunam faol", style="success")])
    else:
        rows.append([btn("btn_subscribe", "success")])
    placeholder = texts.label("menu_placeholder")
    return ReplyKeyboardMarkup(
        keyboard=rows,
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder=(("👑 VIP · " + placeholder) if vip else placeholder)[:64],
    )


def welcome_inline_keyboard(miniapp_url: str | None = None, subscribe_url: str | None = None) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    if miniapp_url and miniapp_url.lower().startswith("https://"):
        rows.append([
            InlineKeyboardButton(
                text=texts.label("wbtn_miniapp"),
                web_app=WebAppInfo(url=miniapp_url),
                style="primary",
            )
        ])
    rows.extend([
        [InlineKeyboardButton(text=texts.label("wbtn_daily"), callback_data="card:daily10:0:0", style="success")],
        [InlineKeyboardButton(text=texts.label("wbtn_smart"), callback_data="card:smart:0:0")],
        [
            InlineKeyboardButton(text=texts.label("wbtn_diag"), callback_data="card:diag20:0:0"),
            InlineKeyboardButton(text=texts.label("wbtn_academy"), callback_data="menu:cats"),
        ],
        [
            InlineKeyboardButton(text=texts.label("wbtn_vocab"), callback_data="srs:v:0:0"),
            InlineKeyboardButton(text=texts.label("wbtn_idioms"), callback_data="idioms:list:all:0"),
        ],
    ])
    if subscribe_url:
        rows.append([InlineKeyboardButton(text=texts.label("wbtn_subscribe"), url=subscribe_url, style="success")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def sprint_hub_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🎯 Smart Adaptive (Zaif nuqta + Xatolar)", callback_data="card:smart:0:0")],
            [
                InlineKeyboardButton(text="🧪 Diagnostika · Kartochka", callback_data="card:diag20:0:0"),
                InlineKeyboardButton(text="⏱ Diagnostika · 30s Poll", callback_data="run:diag20:0:0"),
            ],
            [
                InlineKeyboardButton(text="🔥 Kunlik 10 · Kartochka", callback_data="card:daily10:0:0"),
                InlineKeyboardButton(text="⏱ Kunlik 10 · Poll", callback_data="run:daily10:0:0"),
            ],
            [InlineKeyboardButton(text="🏆 C1 & IELTS Marathon (50 savol)", callback_data="run:marathon50:0:all")],
        ]
    )


def academy_keyboard(categories: list[dict[str, Any]], bot_username: str) -> InlineKeyboardMarkup:
    group_url = f"https://t.me/{bot_username}?startgroup=quiz"
    rows: list[list[InlineKeyboardButton]] = []
    for cat in categories:
        rows.append([
            InlineKeyboardButton(
                text=f"{cat['title']} · {cat['q_count']}",
                callback_data=f"cat:{cat['id']}",
            )
        ])
    rows.append([
        InlineKeyboardButton(text="💬 Idiomlar & Nuances (24)", callback_data="idioms:list:all:0"),
        InlineKeyboardButton(text="📕 PDF Kutubxona", callback_data="menu:pdf"),
    ])
    rows.append([
        InlineKeyboardButton(text="📝 Quiz Tuzuvchi (Word/AI)", callback_data="menu:my_quizzes"),
        InlineKeyboardButton(text="👥 Guruhda Poll", url=group_url),
    ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def units_keyboard(units: list[dict[str, Any]], has_full_access: bool = False) -> InlineKeyboardMarkup:
    """Unit picker. A unit shows 🔒 only when this user really cannot open it."""
    rows: list[list[InlineKeyboardButton]] = []
    pair: list[InlineKeyboardButton] = []
    for u in units:
        tag = "🆓" if (u.get("is_free", 1) or has_full_access) else "🔒"
        btn = InlineKeyboardButton(
            text=f"{tag} Unit {u['unit_number']} · {u['q_count']} savol",
            callback_data=f"bunit:{u['id']}",
        )
        pair.append(btn)
        if len(pair) == 2:
            rows.append(pair)
            pair = []
    if pair:
        rows.append(pair)
    rows.append([InlineKeyboardButton(text="⬅️ Akademiyaga qaytish", callback_data="menu:cats")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def chunks_keyboard(
    source_kind: str,
    source_id: int,
    total_q: int,
    back_callback: str,
) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    chunk_size = 10
    total_chunks = max(1, (total_q + chunk_size - 1) // chunk_size)

    for idx in range(total_chunks):
        start_num = idx * chunk_size + 1
        end_num = min(total_q, (idx + 1) * chunk_size)
        rows.append([
            InlineKeyboardButton(
                text=f"🃏 Kartochka · {start_num}–{end_num}",
                callback_data=f"card:{source_kind}:{source_id}:{idx}",
            ),
            InlineKeyboardButton(
                text=f"⏱ 30s Poll · {start_num}–{end_num}",
                callback_data=f"run:{source_kind}:{source_id}:{idx}",
            ),
        ])

    if total_q > chunk_size:
        rows.append([
            InlineKeyboardButton(
                text=f"🃏 Barchasi Kartochkada ({total_q})",
                callback_data=f"card:{source_kind}:{source_id}:all",
            ),
            InlineKeyboardButton(
                text=f"⏱ Barchasi Poll ({total_q})",
                callback_data=f"run:{source_kind}:{source_id}:all",
            ),
        ])
    rows.append([InlineKeyboardButton(text="⬅️ Orqaga", callback_data=back_callback)])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def inline_question_keyboard(session_id: str, q_idx: int, options: list[str]) -> InlineKeyboardMarkup:
    letters = ["A", "B", "C", "D"]
    rows: list[list[InlineKeyboardButton]] = []
    for i, opt in enumerate(options[:4]):
        lbl = letters[i] if i < len(letters) else str(i + 1)
        rows.append([
            InlineKeyboardButton(
                text=f"{lbl}) {opt[:46]}",
                callback_data=f"iq:{session_id}:{q_idx}:{i}",
            )
        ])
    rows.append([InlineKeyboardButton(text="⏹ Mashqni yakunlash", callback_data=f"iqf:{session_id}")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def inline_feedback_keyboard(session_id: str, next_idx: int, has_next: bool, total: int) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    if has_next:
        rows.append([
            InlineKeyboardButton(
                text=f"➡️ Keyingi savol ({next_idx + 1}/{total})",
                callback_data=f"iqn:{session_id}:{next_idx}",
            ),
            InlineKeyboardButton(text="⏹ Yakunlash", callback_data=f"iqf:{session_id}"),
        ])
    else:
        rows.append([
            InlineKeyboardButton(text="🏁 Yakuniy natijani ko'rish", callback_data=f"iqf:{session_id}")
        ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def poll_stop_keyboard(chat_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="⏹ Poll'ni to'xtatish", callback_data=f"stop:{chat_id}", style="danger")]]
    )


def post_quiz_keyboard(replay_card_cb: str, back_cb: str, error_count: int = 0) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = [
        [
            InlineKeyboardButton(text="🔁 Qayta yechish", callback_data=replay_card_cb),
            InlineKeyboardButton(text="📈 Profil & Radar", callback_data="menu:stats"),
        ]
    ]
    if error_count > 0:
        rows.append([
            InlineKeyboardButton(
                text=f"🧠 Xato Laboratoriyasi ({error_count} ta)",
                callback_data="menu:errors",
            )
        ])
    rows.append([InlineKeyboardButton(text="🎓 Akademiya", callback_data=back_cb)])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def error_lab_keyboard(error_count: int) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    if error_count > 0:
        rows.append([
            InlineKeyboardButton(
                text=f"🃏 Kartochkada yopish ({min(error_count, 20)})",
                callback_data="card:errors:0:all",
            ),
            InlineKeyboardButton(
                text=f"⏱ Poll Arena ({min(error_count, 20)})",
                callback_data="run:errors:0:all",
            ),
        ])
        rows.append([InlineKeyboardButton(text="🧹 Xatolarni tozalash", callback_data="err:clear")])
    rows.append([
        InlineKeyboardButton(text="⚡ Smart Adaptive Mashq", callback_data="card:smart:0:0"),
        InlineKeyboardButton(text="🎓 Akademiya", callback_data="menu:cats"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def srs_vocab_keyboard(idx: int, total: int, word_id: int, word: str, revealed: bool) -> InlineKeyboardMarkup:
    prev_i = (idx - 1) % max(total, 1)
    next_i = (idx + 1) % max(total, 1)
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="👁 Tarjima yopish" if revealed else "👁 Tarjima & Misolni ochish",
                    callback_data=f"srs:v:{idx}:{0 if revealed else 1}",
                ),
                InlineKeyboardButton(text="🔊 Talaffuz (MP3)", callback_data=f"srs:say:{word[:24]}"),
            ],
            [
                InlineKeyboardButton(text="✅ Bilaman (+10 XP)", callback_data=f"srs:rate:{idx}:{word_id}:1"),
                InlineKeyboardButton(text="🔄 Qiyin (Takrorlayman)", callback_data=f"srs:rate:{idx}:{word_id}:0"),
            ],
            [
                InlineKeyboardButton(text="⬅️", callback_data=f"srs:v:{prev_i}:0"),
                InlineKeyboardButton(text=f"{idx + 1} / {total}", callback_data="idioms:noop"),
                InlineKeyboardButton(text="➡️", callback_data=f"srs:v:{next_i}:0"),
            ],
            [
                InlineKeyboardButton(text="🔍 Istalgan so'z audio + IPA", callback_data="srs:lookup"),
                InlineKeyboardButton(text="💬 Idiomlar & Phrasals", callback_data="idioms:list:all:0"),
            ],
        ]
    )


def idiom_cards_keyboard(kind: str, index: int, total: int, term_en: str) -> InlineKeyboardMarkup:
    prev_idx = (index - 1) % max(total, 1)
    next_idx = (index + 1) % max(total, 1)
    speak_phrase = term_en.split("(")[0].replace(" vs ", ", ")[:44]
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="⬅️", callback_data=f"idioms:list:{kind}:{prev_idx}"),
                InlineKeyboardButton(text=f"{index + 1} / {total}", callback_data="idioms:noop"),
                InlineKeyboardButton(text="➡️", callback_data=f"idioms:list:{kind}:{next_idx}"),
            ],
            [
                InlineKeyboardButton(text="✅ Idiom" if kind == "idiom" else "💬 Idiom", callback_data="idioms:list:idiom:0"),
                InlineKeyboardButton(text="✅ Phrasal" if kind == "phrasal" else "🔗 Phrasal", callback_data="idioms:list:phrasal:0"),
                InlineKeyboardButton(text="✅ Nuance" if kind == "nuance" else "⚖️ Nuance", callback_data="idioms:list:nuance:0"),
                InlineKeyboardButton(text="✅ Hammasi" if kind == "all" else "Hammasi", callback_data="idioms:list:all:0"),
            ],
            [
                InlineKeyboardButton(text="🔊 Audio (MP3)", callback_data=f"srs:say:{speak_phrase}"),
                InlineKeyboardButton(text="🔍 Qidirish", callback_data="idioms:search"),
                InlineKeyboardButton(text="📕 PDF", callback_data="pdf:idioms_cards"),
            ],
        ]
    )


def pdf_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="💬 Idioms, Phrasals & Nuances PDF", callback_data="pdf:idioms_cards")],
            [InlineKeyboardButton(text="📘 IELTS & CEFR Lug'at PDF", callback_data="pdf:vocab")],
            [InlineKeyboardButton(text="📗 C1 Collocations & Transformations PDF", callback_data="pdf:collocations")],
            [InlineKeyboardButton(text="📕 CEFR B2–C1 Grammatika PDF", callback_data="pdf:grammar")],
        ]
    )


def profile_radar_keyboard(tg_id: int, settings: BotSettings, has_weak: bool) -> InlineKeyboardMarkup:
    invite_url = f"https://t.me/{settings.bot_username}?start={tg_id}"
    share_text = "Zulayho Teaches English — General English A1–C1, Listening va MP3 Talaffuz studiyasi 👇"
    share_url = f"https://t.me/share/url?url={quote(invite_url, safe='')}&text={quote(share_text, safe='')}"

    rows: list[list[InlineKeyboardButton]] = []
    if has_weak:
        rows.append([
            InlineKeyboardButton(text="🎯 Eng zaif nuqtani hozir yopish", callback_data="card:smart:0:0")
        ])
    rows.append([
        InlineKeyboardButton(text="🏆 Top 10 Reyting", callback_data="menu:board"),
        InlineKeyboardButton(text="🧠 Xato Laboratoriyasi", callback_data="menu:errors"),
    ])
    rows.append([
        InlineKeyboardButton(text="🤝 Hamkasbga ulashish", url=share_url),
        InlineKeyboardButton(text="📕 PDF Kutubxona", callback_data="menu:pdf"),
    ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def share_only_keyboard(tg_id: int, settings: BotSettings) -> InlineKeyboardMarkup:
    invite_url = f"https://t.me/{settings.bot_username}?start={tg_id}"
    share_text = "Zulayho Teaches English — General English A1–C1 va Listening studiyasi 👇"
    share_url = f"https://t.me/share/url?url={quote(invite_url, safe='')}&text={quote(share_text, safe='')}"
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="🤝 Hamkasbga ulashish", url=share_url)]]
    )


def my_quizzes_keyboard(quizzes: list[dict[str, Any]]) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = [
        [InlineKeyboardButton(text="➕ Yangi quiz yaratish", callback_data="myq:create")]
    ]
    for q in quizzes:
        rows.append([
            InlineKeyboardButton(
                text=f"▶️ {q['title'][:28]} ({q['question_count']} savol)",
                callback_data=f"myq:view:{q['id']}",
            ),
            InlineKeyboardButton(text="🗑", callback_data=f"myq:del:{q['id']}"),
        ])
    rows.append([InlineKeyboardButton(text="⬅️ Akademiya", callback_data="menu:cats")])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def quiz_creator_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="📄 Word shablon", callback_data="tpl:docx"),
                InlineKeyboardButton(text="📊 Excel shablon", callback_data="tpl:xlsx"),
            ],
            [
                InlineKeyboardButton(text="🤖 AI prompt", callback_data="tpl:ai"),
                InlineKeyboardButton(text="📝 TXT shablon", callback_data="tpl:txt"),
            ],
            [
                InlineKeyboardButton(text="📕 PDF shablon", callback_data="tpl:pdf"),
                InlineKeyboardButton(text="📖 Ko'rsatma", callback_data="tpl:guide"),
            ],
            [
                InlineKeyboardButton(text="📝 Mening quizlarim", callback_data="menu:my_quizzes"),
                InlineKeyboardButton(text="✖️ Yopish", callback_data="myq:cancel"),
            ],
        ]
    )


def save_draft_keyboard(draft_count: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=f"✅ Saqlash ({draft_count} ta savol)",
                    callback_data="myq:save_draft",
                )
            ],
            [InlineKeyboardButton(text="✖️ Bekor qilish", callback_data="myq:cancel")],
        ]
    )


def admin_keyboard(admin_url: str | None = None) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    if admin_url and admin_url.lower().startswith("https://"):
        rows.append([InlineKeyboardButton(text="👑 Admin Studio", web_app=WebAppInfo(url=admin_url))])
    rows += [
        [InlineKeyboardButton(text="📊 Statistikani yangilash", callback_data="adm:refresh")],
        [InlineKeyboardButton(text="📢 Barcha a'zolarga xabar", callback_data="adm:broadcast")],
    ]
    return InlineKeyboardMarkup(inline_keyboard=rows)
