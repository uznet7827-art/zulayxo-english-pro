from __future__ import annotations

import asyncio
import logging
import os
import secrets
import time
from contextlib import asynccontextmanager, suppress
from pathlib import Path

from aiogram.types import Update
from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .bot import db_backup
from .bot.admin_bot import create_admin_bot_and_dispatcher, setup_admin_bot_profile
from .bot.config import get_bot_settings
from .bot.db import init_bot_tables
from .bot.handlers import create_bot_and_dispatcher, inactivity_nudge_worker, setup_bot_profile
from .bot.seed_banks import seed_bot_banks
from .config import FRONTEND_DIST_DIR
from .database import init_db
from .routers import admin, admin_app, auth, courses, dictionary, exams, miniapp, search
from .seed import seed_database

# Without this, warnings and errors from the bot (logger.exception etc.) never
# reached the Render logs, so failures were invisible.
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logging.getLogger("aiogram.event").setLevel(logging.WARNING)
# httpx logs every request URL, and Telegram URLs contain the bot token.
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)
logger = logging.getLogger("linguapeak.api")

# Updates are handled in the background so Telegram gets its 200 at once.
# Before, the webhook only answered after the handler finished (AI answers,
# MP3s, PDFs), so every user's next message waited in Telegram's queue.
_background_updates: set[asyncio.Task] = set()


def _feed_in_background(dp, bot, update: Update, label: str) -> None:
    async def _run() -> None:
        try:
            await dp.feed_update(bot, update)
        except Exception:
            logger.exception("%s update %s failed", label, update.update_id)

    task = asyncio.create_task(_run())
    _background_updates.add(task)
    task.add_done_callback(_background_updates.discard)
STARTED_AT = time.time()


def _should_use_webhook(settings) -> bool:
    return bool(settings.token and settings.webhook_base_url.lower().startswith("https://"))


def _should_poll_inside_web(settings) -> bool:
    return bool(
        settings.token
        and not _should_use_webhook(settings)
        and os.environ.get("RUN_BOT_IN_WEB", "false").lower() == "true"
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Render's free disk is wiped on every restart: bring back the last backup first.
    await db_backup.restore_latest_backup()
    init_db()
    seed_database()
    init_bot_tables()
    seed_bot_banks()

    settings = get_bot_settings()
    app.state.bot = None
    app.state.dp = None
    app.state.admin_bot = None
    app.state.admin_dp = None
    polling_task: asyncio.Task | None = None
    admin_polling_task: asyncio.Task | None = None

    if _should_use_webhook(settings):
        try:
            bot, dp = create_bot_and_dispatcher(settings)
            webhook_url = f"{settings.webhook_base_url}/api/telegram/webhook"
            await bot.set_webhook(
                url=webhook_url,
                secret_token=settings.webhook_secret,
                drop_pending_updates=False,
                allowed_updates=dp.resolve_used_update_types(),
            )
            await setup_bot_profile(bot, settings)
            app.state.bot = bot
            app.state.dp = dp
            logger.info("Telegram Webhook ulandi: %s", webhook_url)
        except Exception:
            logger.exception("Telegram Webhook ulashda xato")
    elif _should_poll_inside_web(settings):
        bot, dp = create_bot_and_dispatcher(settings)
        await bot.delete_webhook(drop_pending_updates=False)
        await setup_bot_profile(bot, settings)
        app.state.bot = bot
        app.state.dp = dp
        polling_task = asyncio.create_task(
            dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
        )
        logger.info("Telegram Bot polling FastAPI ichida ishga tushdi")

    admin_bundle = create_admin_bot_and_dispatcher()
    if admin_bundle:
        abot, adp = admin_bundle
        app.state.admin_bot = abot
        app.state.admin_dp = adp
        if _should_use_webhook(settings):
            # This used to fail silently, leaving the admin bot deaf with no trace.
            try:
                me = await abot.get_me()
                await abot.set_webhook(
                    url=f"{settings.webhook_base_url}/api/telegram/admin-webhook",
                    secret_token=settings.webhook_secret,
                    drop_pending_updates=False,
                    allowed_updates=adp.resolve_used_update_types(),
                )
                await setup_admin_bot_profile(abot)
                logger.info("Admin bot webhook ulandi: @%s", me.username)
            except Exception:
                logger.exception(
                    "Admin botni ulab bo'lmadi: ADMIN_BOT_TOKEN ni tekshiring (BotFather'dagi token bilan bir xilmi?)"
                )
        elif _should_poll_inside_web(settings):
            with suppress(Exception):
                await abot.delete_webhook(drop_pending_updates=False)
                await setup_admin_bot_profile(abot)
                admin_polling_task = asyncio.create_task(
                    adp.start_polling(abot, allowed_updates=adp.resolve_used_update_types())
                )

    nudge_task: asyncio.Task | None = None
    if app.state.bot is not None:
        nudge_task = asyncio.create_task(inactivity_nudge_worker(app.state.bot))

    backup_task: asyncio.Task | None = None
    if db_backup.backup_enabled():
        backup_task = asyncio.create_task(db_backup.backup_worker())

    try:
        yield
    finally:
        if _background_updates:
            with suppress(Exception):
                await asyncio.wait(list(_background_updates), timeout=10)
        if backup_task:
            backup_task.cancel()
            with suppress(asyncio.CancelledError):
                await backup_task
            # Last copy before the container goes away.
            try:
                await asyncio.wait_for(db_backup.backup_now("server o'chmoqda"), timeout=20)
            except Exception:
                logger.exception("Final database backup failed")
        if nudge_task:
            nudge_task.cancel()
            with suppress(asyncio.CancelledError):
                await nudge_task
        if polling_task:
            polling_task.cancel()
            with suppress(asyncio.CancelledError):
                await polling_task
        if admin_polling_task:
            admin_polling_task.cancel()
            with suppress(asyncio.CancelledError):
                await admin_polling_task
        if app.state.admin_bot is not None:
            with suppress(Exception):
                await app.state.admin_bot.session.close()
        if app.state.bot is not None:
            with suppress(Exception):
                await app.state.bot.session.close()


app = FastAPI(
    title="Zulayho Teaches English API",
    version="1.0.0",
    lifespan=lifespan,
)

cors_origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    "capacitor://localhost",
    "https://localhost",
    "http://localhost",
]
for env_origin in (os.environ.get("RENDER_EXTERNAL_URL"), os.environ.get("PUBLIC_WEB_URL")):
    if env_origin and env_origin.strip():
        cors_origins.append(env_origin.strip().rstrip("/"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(dict.fromkeys(cors_origins)),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def security_headers_middleware(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "geolocation=(), camera=(), microphone=()"
    if request.url.path.startswith("/api"):
        response.headers["X-Frame-Options"] = "DENY"
    else:
        response.headers["Content-Security-Policy"] = (
            "frame-ancestors 'self' https://web.telegram.org https://*.telegram.org"
        )
    if request.url.path.startswith("/api/auth"):
        response.headers["Cache-Control"] = "no-store"
    return response


app.include_router(auth.router)
app.include_router(courses.router)
app.include_router(dictionary.router)
app.include_router(exams.router)
app.include_router(miniapp.router)
app.include_router(search.router)
app.include_router(admin.router)
app.include_router(admin_app.router)


@app.api_route("/api/health", methods=["GET", "HEAD"])
def health_check():
    return {
        "status": "ok",
        "service": "linguapeak-api",
        "uptime_seconds": int(time.time() - STARTED_AT),
    }


@app.api_route("/ping", methods=["GET", "HEAD"])
def keep_alive_ping():
    """Ultra-lightweight 0-DB keep-alive endpoint for Render, cron-job.org, UptimeRobot & GitHub Actions."""
    return {
        "ok": True,
        "awake": True,
        "uptime_seconds": int(time.time() - STARTED_AT),
    }


@app.post("/api/telegram/webhook")
async def telegram_webhook(
    request: Request,
    x_telegram_bot_api_secret_token: str | None = Header(default=None),
):
    settings = get_bot_settings()
    if not x_telegram_bot_api_secret_token or not secrets.compare_digest(
        x_telegram_bot_api_secret_token, settings.webhook_secret
    ):
        raise HTTPException(status_code=403, detail="Invalid Telegram webhook secret")

    bot = getattr(app.state, "bot", None)
    dp = getattr(app.state, "dp", None)
    if bot is None or dp is None:
        raise HTTPException(status_code=503, detail="Telegram bot runtime inactive")

    payload = await request.json()
    update = Update.model_validate(payload, context={"bot": bot})
    _feed_in_background(dp, bot, update, "Main bot")
    return {"ok": True}


@app.post("/api/telegram/admin-webhook")
async def telegram_admin_webhook(
    request: Request,
    x_telegram_bot_api_secret_token: str | None = Header(default=None),
):
    settings = get_bot_settings()
    if not x_telegram_bot_api_secret_token or not secrets.compare_digest(
        x_telegram_bot_api_secret_token, settings.webhook_secret
    ):
        raise HTTPException(status_code=403, detail="Invalid Telegram webhook secret")
    abot = getattr(request.app.state, "admin_bot", None)
    adp = getattr(request.app.state, "admin_dp", None)
    if abot is None or adp is None:
        return {"ok": False}
    payload = await request.json()
    update = Update.model_validate(payload, context={"bot": abot})
    _feed_in_background(adp, abot, update, "Admin bot")
    return {"ok": True}


if FRONTEND_DIST_DIR.exists() and (FRONTEND_DIST_DIR / "index.html").exists():
    assets_dir = FRONTEND_DIST_DIR / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")

    @app.get("/{full_path:path}")
    def serve_spa(full_path: str):
        if full_path.startswith("api/"):
            raise HTTPException(status_code=404, detail="API endpoint not found")
        candidate: Path = (FRONTEND_DIST_DIR / full_path).resolve()
        dist_root = FRONTEND_DIST_DIR.resolve()
        # index.html and sw.js must be re-checked on every load: otherwise browsers
        # (and the Telegram Mini App webview) keep showing the old app after a deploy.
        # Hashed files under /assets can be cached freely.
        no_cache = {"Cache-Control": "no-cache, must-revalidate"}
        if full_path and candidate.is_file() and dist_root in candidate.parents:
            headers = no_cache if candidate.suffix in {".html", ".js", ".webmanifest"} else None
            return FileResponse(str(candidate), headers=headers)
        return FileResponse(str(FRONTEND_DIST_DIR / "index.html"), headers=no_cache)
