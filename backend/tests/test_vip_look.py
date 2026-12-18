import asyncio

from app.bot import keyboards, texts
from app.bot.handlers import notify_vip_change


class FakeBot:
    def __init__(self):
        self.sent = []

    async def send_message(self, chat_id, text, **kw):
        self.sent.append((chat_id, text, kw.get("reply_markup")))


def test_vip_keyboard_has_wallpaper_link():
    kb = keyboards.vip_keyboard("https://example.com/miniapp")
    assert kb.inline_keyboard[0][0].url.startswith("https://t.me/bg/")
    assert kb.inline_keyboard[1][0].web_app.url == "https://example.com/miniapp"


def test_notify_vip_change_sends_background_button_and_removal():
    bot = FakeBot()
    asyncio.run(notify_vip_change(bot, 42, True))
    asyncio.run(notify_vip_change(bot, 42, False))
    assert "VIP" in bot.sent[0][1]
    assert bot.sent[0][2].inline_keyboard[0][0].url == keyboards.VIP_WALLPAPER_URL
    assert bot.sent[1][2].inline_keyboard[0][0].callback_data == "vip:prices"
    assert texts.html_text("vip_status")


def test_old_menu_labels_still_route():
    from app.bot.texts import MenuButton

    class Msg:
        text = "👑 VIP obunam faol"

    assert asyncio.run(MenuButton("btn_subscribe")(Msg()))
    Msg.text = "🎓 Akademiya (CEFR & IELTS)"
    assert asyncio.run(MenuButton("btn_academy")(Msg()))


def test_vip_change_sets_menu_button():
    class MenuBot(FakeBot):
        def __init__(self):
            super().__init__()
            self.menu = []

        async def set_chat_menu_button(self, chat_id=None, menu_button=None):
            self.menu.append((chat_id, menu_button))

    bot = MenuBot()
    asyncio.run(notify_vip_change(bot, 7, True))
    asyncio.run(notify_vip_change(bot, 7, False))
    assert bot.menu[0][0] == 7 and bot.menu[1][1].type == "default"


def test_current_menu_labels_route_even_with_a_crown():
    from app.bot.texts import MenuButton

    class Msg:
        text = texts.label("btn_subscribe")  # "👑 VIP olish" itself starts with the crown

    assert asyncio.run(MenuButton("btn_subscribe")(Msg()))
    for key in ("btn_miniapp", "btn_ai", "btn_academy", "btn_smart", "btn_errors", "btn_vocab", "btn_profile"):
        Msg.text = texts.label(key)
        assert asyncio.run(MenuButton(key)(Msg())), key
