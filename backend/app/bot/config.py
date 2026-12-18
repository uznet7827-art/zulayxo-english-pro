from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass
from dotenv import load_dotenv

from ..config import BASE_DIR, SECRET_KEY

load_dotenv(BASE_DIR / ".env")


@dataclass(frozen=True)
class BotSettings:
    token: str
    bot_username: str
    brand_title: str
    admin_chat_ids: tuple[int, ...]
    required_referrals: int
    public_web_url: str
    webhook_base_url: str
    community_channel_url: str
    community_channel_id: str
    support_handle: str
    vip_handle: str
    subscribe_url: str
    trial_days: int
    price_one: str = "49 000"
    price_all: str = "199 000"

    @property
    def is_https_web(self) -> bool:
        return self.public_web_url.lower().startswith("https://")

    @property
    def webhook_secret(self) -> str:
        raw = os.environ.get("TELEGRAM_WEBHOOK_SECRET", "").strip()
        if raw:
            return raw
        return hashlib.sha256(f"{SECRET_KEY}:{self.token}".encode("utf-8")).hexdigest()[:32]


def get_bot_settings() -> BotSettings:
    admins_raw = os.environ.get("ADMIN_CHAT_IDS", "5394928008")
    admin_ids = tuple(
        int(x.strip()) for x in admins_raw.split(",") if x.strip().lstrip("-").isdigit()
    )
    webhook_url = (
        os.environ.get("WEBHOOK_BASE_URL") or os.environ.get("RENDER_EXTERNAL_URL") or ""
    ).strip().rstrip("/")
    public_web = (
        os.environ.get("PUBLIC_WEB_URL")
        or os.environ.get("RENDER_EXTERNAL_URL")
        or "http://127.0.0.1:8000"
    ).strip().rstrip("/")
    return BotSettings(
        token=os.environ.get("TELEGRAM_BOT_TOKEN", "").strip(),
        bot_username=os.environ.get("BOT_USERNAME", "Zulayxo1eng_bot").strip().lstrip("@"),
        brand_title=os.environ.get("BOT_BRAND", "Zulayho Teaches English").strip(),
        admin_chat_ids=admin_ids or (5394928008,),
        required_referrals=max(0, int(os.environ.get("REQUIRED_REFERRALS", "3"))),
        public_web_url=public_web,
        webhook_base_url=webhook_url,
        community_channel_url=os.environ.get("COMMUNITY_CHANNEL_URL", "").strip(),
        community_channel_id=os.environ.get("COMMUNITY_CHANNEL_ID", "").strip(),
        support_handle=os.environ.get("SUPPORT_HANDLE", "@Xoldarxojayev").strip(),
        vip_handle=os.environ.get("VIP_HANDLE", "@Xoldarxojayev").strip(),
        subscribe_url=os.environ.get("SUBSCRIBE_URL", "https://t.me/Active_Copywriter").strip(),
        trial_days=max(0, int(os.environ.get("TRIAL_DAYS", "3") or 3)),
        price_one=os.environ.get("PRICE_ONE_SECTION", "49 000").strip() or "49 000",
        price_all=os.environ.get("PRICE_ALL_SECTIONS", "199 000").strip() or "199 000",
    )
