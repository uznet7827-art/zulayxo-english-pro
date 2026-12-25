"""Bot texts and button labels the admin can change from the Admin Studio.

Every text has a built-in default. An admin override is stored in the
bot_meta table under "txt:<key>" and used right away (no redeploy).

Admin texts are plain text: **double stars** make bold, and {placeholders}
listed for each text are filled in by the bot. Everything else is escaped,
so a stray "<" can never break a Telegram message.
"""
from __future__ import annotations

import html
import re
import threading
from dataclasses import dataclass, field

from aiogram.filters import BaseFilter
from aiogram.types import Message

from ..database import db_session

PREFIX = "txt:"


@dataclass(frozen=True)
class TextDef:
    key: str
    group: str  # "messages" | "menu" | "start_buttons"
    label: str
    default: str
    placeholders: tuple[str, ...] = field(default_factory=tuple)
    max_len: int = 2000
    is_button: bool = False


_DEFS: list[TextDef] = [
    # --- Messages ---
    TextDef(
        "welcome", "messages", "Salomlashish (/start)",
        "✨ **{brand} — {name}**\n\n"
        "🔥 Streak: **{streak} kun**  ·  ⚡ XP: **{xp}**  ·  **{badge}**\n\n"
        "Ingliz tili (**A1 dan C1 gacha & IELTS**) bo‘yicha shaxsiy mashg‘ulot studiyangiz:\n\n"
        "▸ **💬 Native Idioms & Phrasal Verbs** — British Council va jonli C1 iboralari\n"
        "▸ **📝 Error Spotting & Transformations** — imtihon tuzoqlari va Cambridge C1 mashqlar\n"
        "▸ **⚖️ Confusable Words & Academic Style** — Affect/Effect, Lay/Lie, Hedging\n"
        "▸ **🎙 Neyral MP3 Talaffuz & SRS** — britancha ovozli lug‘at va bilim radari\n\n"
        "Pastdagi studiya menyusidan boshlang 👇",
        ("name", "brand", "streak", "xp", "badge"), 3500,
    ),
    TextDef("menu_ready", "messages", "/start dagi birinchi qisqa xabar", "Studiya menyusi faol 👇", (), 200),
    TextDef(
        "help", "messages", "Yordam (/help)",
        "📖 **{brand} — buyruqlar**\n\n"
        "/start — Menyu\n"
        "/smart — Mashq\n"
        "/daily — Kunlik test (10 savol)\n"
        "/test20 — Daraja testi (20 savol)\n"
        "/modules — Darslar\n"
        "/errors — Xatolar ustida ishlash\n"
        "/vocab — Lug‘at\n"
        "/word so‘z — So‘z talaffuzi\n"
        "/idioms — Idiomlar\n"
        "/pdf — PDF kitoblar\n"
        "/myquiz — O‘z testingizni yarating\n"
        "/ai savol — AI Ustoz\n"
        "/status — Profil\n"
        "/obuna — VIP olish\n"
        "/stop — Pollni to‘xtatish",
        ("brand",), 3500,
    ),
    TextDef(
        "ai_intro", "messages", "AI Ustoz — kirish xabari",
        "🤖 **AI Ustoz** — ingliz tilini endi boshlayotganlar uchun yordamchi.\n\n"
        "Savolingizni oddiy yozing, masalan:\n"
        "• «a» va «an» qachon ishlatiladi?\n"
        "• «I am go to school» to‘g‘rimi?\n"
        "• «Kitob» inglizcha nima bo‘ladi?\n\n"
        "Ustoz oxirgi savollaringizni eslab qoladi. Tugatish uchun pastdagi tugmani bosing.",
        (), 2000,
    ),
    TextDef(
        "unknown", "messages", "Tushunilmagan xabarga javob",
        "🤔 Bu xabarni tushunmadim.\n\n"
        "Pastdagi menyudan bo‘lim tanlang 👇\n"
        "So‘z talaffuzi uchun: /word so‘z\n"
        "Savol berish uchun: /ai savolingiz",
        (), 1000,
    ),
    TextDef(
        "nudges", "messages", "Eslatma xabarlari (har biri --- bilan ajratiladi)",
        "🍽 **Miyaga ham tushlik kerak, {name}!** Bitta qisqa test — va bugungi rejangiz bajarildi.\n---\n"
        "🌟 **{name}**, bugun yana 5 ta savol yechib, ingliz tilini mustahkamlab qo‘ymaymizmi?\n---\n"
        "🔥 **{name}**, sizning **{xp} XP** natijangiz kutmoqda! Hozir 1 ta qisqa mashq bajarib, darajangizni oshiring.\n---\n"
        "🚀 **{name}**, har kuni oz-ozdan mashq qilish katta natija beradi! Qoidani ko‘rib, 5 ta test yechib ko‘ring.",
        ("name", "xp"), 3000,
    ),
    TextDef(
        "subscribe_info", "messages", "«VIP olish» xabari (narxlar)",
        "👑 **VIP obuna**\n\n"
        "📘 1 ta bo‘lim — **{price_one} so‘m**\n"
        "📚 Hamma bo‘limlar — **{price_all} so‘m**\n\n"
        "VIP bilan: AI Ustoz cheksiz, barcha darslar, talaffuz cheksiz, reytingda Top 50.\n\n"
        "Holatingiz: {status}\n\n"
        "Tanlang — adminga yozasiz, to‘lov va ochish admin orqali 👇",
        ("status", "price_one", "price_all"), 2000,
    ),
    TextDef(
        "paywall", "messages", "Sinov tugaganda chiqadigan xabar",
        "🔒 **3 kunlik bepul sinov muddatingiz tugadi.**\n\n"
        "AI Ustoz va Premium darslardan foydalanishni davom ettirish uchun obuna oling. "
        "Bepul darslar va mashqlar ochiq qoladi.",
        (), 1000,
    ),
    TextDef(
        "tts_limit", "messages", "Talaffuz limiti tugaganda",
        "🔇 Bugungi **{limit} ta** bepul talaffuz tugadi. Ertaga yana tinglashingiz mumkin.\n\n"
        "💎 Pro obuna bilan talaffuz cheksiz.",
        ("limit",), 800,
    ),
    TextDef(
        "vip_granted", "messages", "VIP ochilganda o‘quvchiga xabar",
        "👑 **Tabriklaymiz! Sizga VIP (Premium) obuna ochildi.**\n\n"
        "• 🤖 AI Ustoz cheklovsiz\n"
        "• 🔓 Barcha 30 000+ savol va 300 ta Premium dars\n"
        "• 🎙 Talaffuz cheksiz\n"
        "• 🏆 Reytingda Top 50\n"
        "• ✨ Mini App'da oltin VIP dizayn\n\n"
        "🎨 Chatga maxsus **VIP oltin fon** qo‘yish uchun pastdagi tugmani bosing, "
        "keyin Telegram oynasida «Apply / Qo‘llash» ni bosing.",
        (), 1500,
    ),
    TextDef(
        "vip_status", "messages", "VIP o‘quvchi «Obuna» tugmasini bosganda",
        "👑 **Sizda VIP (Premium) obuna faol.**\n\n"
        "Hamma imkoniyatlar ochiq. Chatga VIP oltin fonni qo‘yish yoki qayta qo‘yish uchun pastdagi tugmani bosing 👇",
        (), 1000,
    ),
    TextDef(
        "vip_removed", "messages", "VIP o‘chirilganda o‘quvchiga xabar",
        "ℹ️ VIP obunangiz muddati tugadi. Davom ettirish uchun «👑 VIP olish» tugmasini bosing.",
        (), 800,
    ),
    # --- Bottom menu (reply keyboard) ---
    TextDef("btn_miniapp", "menu", "Mini App tugmasi", "📱 Ilova", (), 40, True),
    TextDef("btn_smart", "menu", "Tezkor mashq tugmasi", "⚡ Mashq", (), 40, True),
    TextDef("btn_ai", "menu", "AI Ustoz tugmasi", "🤖 AI Ustoz", (), 40, True),
    TextDef("btn_academy", "menu", "Akademiya tugmasi", "🎓 Darslar", (), 40, True),
    TextDef("btn_errors", "menu", "Xato Laboratoriyasi tugmasi", "🧠 Xatolar", (), 40, True),
    TextDef("btn_vocab", "menu", "Lug‘at tugmasi", "🎙 Lug'at", (), 40, True),
    TextDef("btn_profile", "menu", "Profil tugmasi", "📊 Profil", (), 40, True),
    TextDef("btn_subscribe", "menu", "Obuna olish tugmasi", "👑 VIP olish", (), 40, True),
    TextDef("menu_placeholder", "menu", "Yozish maydonidagi kulrang matn", "Bo'lim tanlang...", (), 64, True),
    # --- Buttons under the /start message ---
    TextDef("wbtn_miniapp", "start_buttons", "Mini App", "📱 Ilovani ochish", (), 60, True),
    TextDef("wbtn_daily", "start_buttons", "Kunlik test", "🎯 Kunlik test", (), 60, True),
    TextDef("wbtn_smart", "start_buttons", "Smart mashq", "⚡ Mashq", (), 60, True),
    TextDef("wbtn_diag", "start_buttons", "Diagnostika", "🧪 Daraja testi", (), 60, True),
    TextDef("wbtn_academy", "start_buttons", "Akademiya", "🎓 Darslar", (), 60, True),
    TextDef("wbtn_vocab", "start_buttons", "Lug‘at", "🎙 Lug'at", (), 60, True),
    TextDef("wbtn_idioms", "start_buttons", "Idiomlar", "💬 Idiomlar", (), 60, True),
    TextDef("wbtn_subscribe", "start_buttons", "Obuna olish", "👑 VIP olish", (), 60, True),
]

DEFS: dict[str, TextDef] = {d.key: d for d in _DEFS}
MENU_BUTTON_KEYS = (
    "btn_miniapp", "btn_smart", "btn_ai", "btn_academy", "btn_errors", "btn_vocab", "btn_profile", "btn_subscribe",
)

_cache: dict[str, str] | None = None
_lock = threading.Lock()


def _load() -> dict[str, str]:
    global _cache
    with _lock:
        if _cache is None:
            try:
                with db_session() as conn:
                    rows = conn.execute(
                        "SELECT key, val FROM bot_meta WHERE key LIKE ?", (PREFIX + "%",)
                    ).fetchall()
                _cache = {r["key"][len(PREFIX):]: r["val"] for r in rows}
            except Exception:
                return {}
        return _cache


def invalidate() -> None:
    global _cache
    with _lock:
        _cache = None


def get(key: str) -> str:
    """Current raw text (admin override or default)."""
    d = DEFS[key]
    val = _load().get(key)
    return val if val else d.default


def is_overridden(key: str) -> bool:
    return bool(_load().get(key))


class TextError(ValueError):
    pass


def validate(key: str, value: str) -> str:
    if key not in DEFS:
        raise TextError("Bunday matn yo‘q.")
    d = DEFS[key]
    val = value.replace("\r\n", "\n").strip()
    if not val:
        raise TextError("Matn bo‘sh bo‘lishi mumkin emas.")
    if len(val) > d.max_len:
        raise TextError(f"Juda uzun: ko‘pi bilan {d.max_len} belgi.")
    if d.is_button:
        if "\n" in val:
            raise TextError("Tugma nomi bir qatorda bo‘lishi kerak.")
        if val.startswith("/"):
            raise TextError("Tugma nomi / bilan boshlanmasin.")
    if key in MENU_BUTTON_KEYS:
        others = {get(k) for k in MENU_BUTTON_KEYS if k != key}
        if val in others:
            raise TextError("Bu nom boshqa menyu tugmasida bor. Har bir tugma nomi har xil bo‘lsin.")
    unknown = set(re.findall(r"\{(\w+)\}", val)) - set(d.placeholders)
    if unknown:
        allowed = ", ".join("{" + p + "}" for p in d.placeholders) or "yo‘q"
        raise TextError(f"Noma’lum o‘zgaruvchi: {', '.join('{' + u + '}' for u in sorted(unknown))}. Ruxsat etilgan: {allowed}.")
    return val


def set_text(key: str, value: str) -> None:
    val = validate(key, value)
    with db_session() as conn:
        if val == DEFS[key].default:
            conn.execute("DELETE FROM bot_meta WHERE key = ?", (PREFIX + key,))
        else:
            conn.execute(
                "INSERT INTO bot_meta (key, val) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET val = excluded.val",
                (PREFIX + key, val),
            )
    invalidate()


def reset_text(key: str) -> None:
    if key not in DEFS:
        raise TextError("Bunday matn yo‘q.")
    with db_session() as conn:
        conn.execute("DELETE FROM bot_meta WHERE key = ?", (PREFIX + key,))
    invalidate()


def render(raw: str, **values: object) -> str:
    """Admin plain text -> safe Telegram HTML, with {placeholders} filled."""
    out = html.escape(raw, quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out, flags=re.S)
    for name, value in values.items():
        out = out.replace("{" + name + "}", html.escape(str(value), quote=False))
    return out


def html_text(key: str, **values: object) -> str:
    return render(get(key), **values)


def variants(key: str) -> list[str]:
    """Texts that hold several messages separated by a '---' line."""
    parts = [p.strip() for p in re.split(r"\n\s*---\s*\n", get(key))]
    return [p for p in parts if p] or [DEFS[key].default]


def label(key: str) -> str:
    return get(key)


VIP_PREFIX = "👑 "

# Older labels, so keyboards already sent to users keep working.
LEGACY_LABELS: dict[str, tuple[str, ...]] = {'btn_miniapp': ('🚀 Zulayho App (Mini App)',), 'btn_smart': ('⚡ Tezkor Mashq (Smart Quiz)',), 'btn_ai': ('🤖 AI Ustoz',), 'btn_academy': ('🎓 Akademiya (CEFR & IELTS)',), 'btn_errors': ('🧠 Xato Laboratoriyasi',), 'btn_vocab': ("🎙 Talaffuz & SRS Lug'at",), 'btn_profile': ('📈 Profil & Radar',), 'btn_subscribe': ('💎 Obuna olish',)}
LEGACY_LABELS["btn_subscribe"] += ("VIP obunam faol",)


class MenuButton(BaseFilter):
    """Matches a bottom-menu button by its current label or its default label
    (so keyboards already sent to users keep working after a rename)."""

    def __init__(self, key: str) -> None:
        self.key = key

    async def __call__(self, message: Message) -> bool:
        text = message.text or ""
        if not text:
            return False
        names = (get(self.key), DEFS[self.key].default, *LEGACY_LABELS.get(self.key, ()))
        # Old VIP menus put a crown in front of every label.
        plain = text[len(VIP_PREFIX):] if text.startswith(VIP_PREFIX) else text
        return text in names or plain in names


def admin_listing() -> list[dict[str, object]]:
    return [
        {
            "key": d.key,
            "group": d.group,
            "label": d.label,
            "default": d.default,
            "value": get(d.key),
            "overridden": is_overridden(d.key),
            "placeholders": list(d.placeholders),
            "max_len": d.max_len,
            "is_button": d.is_button,
        }
        for d in _DEFS
    ]
