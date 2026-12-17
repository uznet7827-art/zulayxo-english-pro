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
    assert "VIP" in bot.sent[1][1]
    assert bot.sent[1][2].inline_keyboard[0][0].url == keyboards.VIP_WALLPAPER_URL
    assert bot.sent[0][2].keyboard[0][0].text.startswith("👑")  # crowned bottom menu
    assert bot.sent[3][2].inline_keyboard[0][0].url.startswith("https://t.me/")
    assert texts.html_text("vip_status")


def test_vip_menu_is_crowned_and_still_routes():
    from app.bot.texts import MenuButton

    kb = keyboards.main_reply_keyboard("https://example.com/miniapp", vip=True)
    labels = [b.text for row in kb.keyboard for b in row]
    assert all(t.startswith("👑 ") for t in labels)
    assert kb.keyboard[-1][0].text == "👑 VIP obunam faol"

    class Msg:
        text = "👑 " + texts.label("btn_ai")

    assert asyncio.run(MenuButton("btn_ai")(Msg()))
    plain = keyboards.main_reply_keyboard("https://example.com/miniapp", vip=False)
    assert not plain.keyboard[0][0].text.startswith("👑")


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
