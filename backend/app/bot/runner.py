from __future__ import annotations

import asyncio
import logging

from ..database import init_db
from ..seed import seed_database
from . import db_backup
from .config import get_bot_settings
from .db import init_bot_tables
from .handlers import create_bot_and_dispatcher, inactivity_nudge_worker, setup_bot_profile
from .seed_banks import seed_bot_banks

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("linguapeak.bot")


async def run_bot_forever() -> None:
    await db_backup.restore_latest_backup()
    init_db()
    seed_database()
    init_bot_tables()
    seed_bot_banks()

    settings = get_bot_settings()
    bot, dp = create_bot_and_dispatcher(settings)

    await bot.delete_webhook(drop_pending_updates=False)
    await setup_bot_profile(bot, settings)

    me = await bot.get_me()
    logger.info("Bot ishga tushdi: @%s (id=%s)", me.username, me.id)
    nudge_task = asyncio.create_task(inactivity_nudge_worker(bot))
    backup_task = asyncio.create_task(db_backup.backup_worker()) if db_backup.backup_enabled() else None
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        nudge_task.cancel()
        if backup_task:
            backup_task.cancel()
            try:
                await asyncio.wait_for(db_backup.backup_now("bot to'xtadi"), timeout=20)
            except Exception:
                logger.exception("Final database backup failed")


if __name__ == "__main__":
    asyncio.run(run_bot_forever())
