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


def subscribe_keyboard(url: str | None = None) -> InlineKeyboardMarkup:
    """«VIP olish»: opens the price message (prices + write to the admin)."""
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text=texts.label("wbtn_subscribe"), callback_data="vip:prices", style="success")]]
    )


def _admin_chat_link(url: str, message: str) -> str:
    from urllib.parse import quote

    if url.startswith("https://t.me/") and "?" not in url:
        return f"{url}?text={quote(message)}"
    return url


def vip_prices_keyboard(url: str, tg_id: int, price_one: str, price_all: str) -> InlineKeyboardMarkup:
    """Each option opens a chat with Zulayho / admin, with the request already typed."""
    one = _admin_chat_link(url, f"Salom! VIP olmoqchiman: 1 ta bo'lim ({price_one} so'm). ID: {tg_id}. Qaysi bo'lim: ")
    full = _admin_chat_link(url, f"Salom! VIP olmoqchiman: hamma bo'limlar ({price_all} so'm). ID: {tg_id}")
    talk = _admin_chat_link(url, f"Salom! VIP obuna bo'yicha savolim bor. ID: {tg_id}")
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=f"📘 1 bo'lim — {price_one} so'm", url=one, style="primary")],
            [InlineKeyboardButton(text=f"📚 Hammasi — {price_all} so'm", url=full, style="success")],
            [InlineKeyboardButton(text="💬 Ustozga yozish", url=talk)],
        ]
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
    """Bottom menu: streamlined 6-button layout (3 rows x 2), two per row.
    Colours: blue = main tools (Ilova, AI Ustoz), green = VIP olish.
    Labels are editable in the Admin Studio (texts.btn_*)."""
    order: list[tuple[str, str | None]] = []
    if miniapp_url and miniapp_url.lower().startswith("https://"):
        order.append(("btn_miniapp", "primary"))
    order += [
        ("btn_ai", "primary"),
        ("btn_academy", None),
        ("btn_smart", None),
        ("btn_profile", None),
        ("btn_subscribe", "success"),
    ]
    buttons = [
        KeyboardButton(text=texts.label(k), style=st) if st else KeyboardButton(text=texts.label(k))
        for k, st in order
    ]
    rows = [buttons[i : i + 2] for i in range(0, len(buttons), 2)]
    return ReplyKeyboardMarkup(
        keyboard=rows,
        resize_keyboard=True,
        one_time_keyboard=False,
        input_field_placeholder=texts.label("menu_placeholder"),
    )


def welcome_inline_keyboard(miniapp_url: str | None = None, subscribe_url: str | None = None) -> InlineKeyboardMarkup:
    """Focused, non-distracting /start actions (max 4 buttons)."""
    rows: list[list[InlineKeyboardButton]] = []
    if miniapp_url and miniapp_url.lower().startswith("https://"):
        rows.append([
            InlineKeyboardButton(
                text=texts.label("wbtn_miniapp"),
                web_app=WebAppInfo(url=miniapp_url),
                style="primary",
            )
        ])
    rows.append([
        InlineKeyboardButton(text="🧪 Bilimni baholash", callback_data="card:diag20:0:0"),
        InlineKeyboardButton(text=texts.label("wbtn_academy"), callback_data="menu:cats"),
    ])
    if subscribe_url:
        rows.append([InlineKeyboardButton(text=texts.label("wbtn_subscribe"), callback_data="vip:prices", style="success")])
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
        InlineKeyboardButton(text="🎙 SRS Lug'at", callback_data="srs:v:0:0"),
        InlineKeyboardButton(text="💬 Idiomlar (24)", callback_data="idioms:list:all:0"),
        InlineKeyboardButton(text="📕 PDF", callback_data="menu:pdf"),
    ])
    rows.append([
        InlineKeyboardButton(text="🧠 Xatolar", callback_data="menu:errors"),
        InlineKeyboardButton(text="📝 Quiz Tuzuvchi", callback_data="menu:my_quizzes"),
        InlineKeyboardButton(text="👥 Guruhda Poll", url=group_url),
    ])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def _unit_track(u: dict[str, Any]) -> str:
    num = int(u.get("unit_number") or 0)
    if 100 < num < 200:
        return "grammar"
    if num >= 200:
        return "vocab"
    return "core"


def units_keyboard(
    units: list[dict[str, Any]],
    has_full_access: bool = False,
    *,
    cat_id: int | None = None,
    track: str = "all",
    page: int = 0,
) -> InlineKeyboardMarkup:
    """Unit picker with track filter (Grammar/Vocabulary) + pagination for 60-topic levels."""
    rows: list[list[InlineKeyboardButton]] = []
    use_tracks = len(units) > 12 and cat_id is not None

    if use_tracks:
        g_cnt = sum(1 for u in units if _unit_track(u) == "grammar")
        v_cnt = sum(1 for u in units if _unit_track(u) == "vocab")
        track_row: list[InlineKeyboardButton] = []
        if g_cnt:
            lbl = f"{'✓ ' if track == 'grammar' else ''}📘 Grammar ({g_cnt})"
            track_row.append(InlineKeyboardButton(text=lbl, callback_data=f"cat:{cat_id}:grammar:0"))
        if v_cnt:
            lbl = f"{'✓ ' if track == 'vocab' else ''}📚 Vocab ({v_cnt})"
            track_row.append(InlineKeyboardButton(text=lbl, callback_data=f"cat:{cat_id}:vocab:0"))
        if track_row:
            rows.append(track_row)

        filtered = [u for u in units if track == "all" or _unit_track(u) == track]
        per_page = 10
        total_pages = max(1, (len(filtered) + per_page - 1) // per_page)
        page = max(0, min(page, total_pages - 1))
        visible = filtered[page * per_page : (page + 1) * per_page]

        for u in visible:
            tag = "🆓" if (u.get("is_free", 1) or has_full_access) else "🔒"
            title_short = str(u.get("title") or f"Unit {u['unit_number']}").replace("📘 ", "").replace("📚 ", "")[:40]
            rows.append([
                InlineKeyboardButton(
                    text=f"{tag} {title_short} · {u['q_count']}",
                    callback_data=f"bunit:{u['id']}",
                )
            ])

        if total_pages > 1:
            nav: list[InlineKeyboardButton] = []
            if page > 0:
                nav.append(InlineKeyboardButton(text="⬅️ Oldingi", callback_data=f"cat:{cat_id}:{track}:{page - 1}"))
            nav.append(InlineKeyboardButton(text=f"📄 {page + 1}/{total_pages}", callback_data=f"cat:{cat_id}:{track}:{page}"))
            if page + 1 < total_pages:
                nav.append(InlineKeyboardButton(text="Keyingi ➡️", callback_data=f"cat:{cat_id}:{track}:{page + 1}"))
            rows.append(nav)
    else:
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


def inline_feedback_keyboard(
    session_id: str,
    next_idx: int,
    has_next: bool,
    total: int,
    *,
    bonus_milestone: int | None = None,
) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    if bonus_milestone and bonus_milestone > 0:
        rows.append([
            InlineKeyboardButton(
                text=f"🎮 {bonus_milestone}-Savol Bonus O'yini (+25 XP)",
                callback_data=f"game:b:{session_id}:{bonus_milestone}",
                style="success",
            )
        ])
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


def bonus_game_keyboard(
    session_id: str,
    milestone: int,
    step: int,
    score: int,
    options: list[tuple[str, bool]],
    next_idx: int,
    has_next: bool,
) -> InlineKeyboardMarkup:
    """3-round Word-Match Blitz buttons for every 10th quiz question."""
    rows: list[list[InlineKeyboardButton]] = []
    for label, is_ok in options[:4]:
        rows.append([
            InlineKeyboardButton(
                text=label[:44],
                callback_data=f"game:p:{session_id}:{milestone}:{step}:{1 if is_ok else 0}:{score}",
            )
        ])
    resume_cb = f"iqn:{session_id}:{next_idx}" if has_next else f"iqf:{session_id}"
    rows.append([InlineKeyboardButton(text="⏭ O'tkazib yuborish", callback_data=resume_cb)])
    return InlineKeyboardMarkup(inline_keyboard=rows)


def bonus_game_done_keyboard(session_id: str, next_idx: int, has_next: bool) -> InlineKeyboardMarkup:
    cb_data = f"iqn:{session_id}:{next_idx}" if has_next else f"iqf:{session_id}"
    label = f"▶️ Testni davom ettirish ({next_idx + 1}-savol)" if has_next else "🏁 Yakuniy natijani ko'rish"
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=label, callback_data=cb_data, style="success")]])


def poll_stop_keyboard(chat_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="⏹ Poll'ni to'xtatish", callback_data=f"stop:{chat_id}", style="danger")]]
    )


def post_quiz_keyboard(
    replay_card_cb: str,
    back_cb: str,
    error_count: int = 0,
    cert_cb: str | None = None,
) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []
    if cert_cb:
        rows.append([InlineKeyboardButton(text="📜 Sertifikatni yuklash (PDF)", callback_data=cert_cb, style="success")])
    rows.append([
        InlineKeyboardButton(text="🔁 Qayta yechish", callback_data=replay_card_cb),
        InlineKeyboardButton(text="📈 Profil & Radar", callback_data="menu:stats"),
    ])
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
