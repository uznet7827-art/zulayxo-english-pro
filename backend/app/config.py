from __future__ import annotations

import os
import secrets
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = BASE_DIR.parent
FRONTEND_DIST_DIR = PROJECT_ROOT / "frontend" / "dist"
DB_PATH = Path(os.environ.get("APP_DB_PATH", str(BASE_DIR / "ielts_platform.db")))
SECRET_FILE = BASE_DIR / ".dev_secret"


def get_secret_key() -> str:
    env_secret = os.environ.get("APP_SECRET")
    if env_secret:
        return env_secret
    if SECRET_FILE.exists():
        return SECRET_FILE.read_text(encoding="utf-8").strip()
    generated = secrets.token_urlsafe(48)
    SECRET_FILE.write_text(generated, encoding="utf-8")
    return generated


SECRET_KEY = get_secret_key()
TOKEN_TTL_SECONDS = 60 * 60 * 24 * 7  # 7 days
