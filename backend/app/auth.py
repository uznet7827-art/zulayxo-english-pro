from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import re
import secrets
import struct
import time
from typing import Any
from urllib.parse import quote

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from . import config
from .database import db_session

bearer_scheme = HTTPBearer(auto_error=False)

PBKDF2_ITERATIONS = 310_000
ACCESS_TOKEN_TTL_SECONDS = 60 * 15  # 15 minutes short-lived access token
REFRESH_TOKEN_TTL_SECONDS = 60 * 60 * 24 * 14  # 14 days rotating refresh token
CHALLENGE_TOKEN_TTL_SECONDS = 60 * 5  # 5 minutes for 2FA challenge
MAX_LOGIN_FAILURES = 5
LOCKOUT_SECONDS = 300  # 5 minutes

COMMON_WEAK_PASSWORDS = {
    "123456",
    "12345678",
    "123456789",
    "password",
    "password123",
    "qwerty123",
    "admin123",
    "student123",
    "11111111",
    "letmein1",
}


def hash_password(password: str, iterations: int = PBKDF2_ITERATIONS) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), iterations)
    return f"pbkdf2_sha256${iterations}${salt}${digest.hex()}"


def verify_password(password: str, stored_hash: str) -> tuple[bool, bool]:
    """Returns (is_valid, needs_rehash)."""
    parts = stored_hash.split("$")
    if len(parts) == 3:
        scheme, salt, expected_hex = parts
        iterations = 120_000
    elif len(parts) == 4:
        scheme, iter_str, salt, expected_hex = parts
        try:
            iterations = int(iter_str)
        except ValueError:
            return False, False
    else:
        return False, False

    if scheme != "pbkdf2_sha256":
        return False, False

    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), iterations)
    valid = hmac.compare_digest(digest.hex(), expected_hex)
    return valid, (valid and iterations < PBKDF2_ITERATIONS)


# Precomputed dummy hash for constant-time unknown-user defense
_DUMMY_HASH = hash_password("DummyTimingDefense#99!", iterations=PBKDF2_ITERATIONS)


def dummy_password_check(password: str) -> None:
    verify_password(password, _DUMMY_HASH)


def validate_password_strength(password: str, username: str = "") -> None:
    if len(password) < 8:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Parol kamida 8 ta belgidan iborat bo‘lishi kerak")
    if password.lower() in COMMON_WEAK_PASSWORDS:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Bu parol juda oddiy, boshqa parol tanlang")
    if username and username.lower() in password.lower():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Parol ichida username qatnashmasligi kerak")
    if not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Parolda kamida bitta harf va bitta raqam bo‘lishi shart")


def hash_token_secret(raw: str) -> str:
    return hmac.new(config.SECRET_KEY.encode("utf-8"), raw.encode("utf-8"), hashlib.sha256).hexdigest()


def _b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64url_decode(data: str) -> bytes:
    padding = "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding)


def _sign_jwt(payload_obj: dict[str, Any]) -> str:
    header = _b64url_encode(json.dumps({"alg": "HS256", "typ": "JWT"}).encode("utf-8"))
    payload = _b64url_encode(json.dumps(payload_obj).encode("utf-8"))
    signing_input = f"{header}.{payload}".encode("ascii")
    sig = hmac.new(config.SECRET_KEY.encode("utf-8"), signing_input, hashlib.sha256).digest()
    return f"{header}.{payload}.{_b64url_encode(sig)}"


def decode_jwt(token: str, expected_type: str = "access") -> dict[str, Any]:
    try:
        header, payload, sig = token.split(".", 2)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Noto‘g‘ri token formati") from exc

    signing_input = f"{header}.{payload}".encode("ascii")
    expected_sig = hmac.new(config.SECRET_KEY.encode("utf-8"), signing_input, hashlib.sha256).digest()
    if not hmac.compare_digest(_b64url_encode(expected_sig), sig):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token imzosi noto‘g‘ri")

    try:
        data = json.loads(_b64url_decode(payload).decode("utf-8"))
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token buzilgan") from exc

    if int(data.get("exp", 0)) < int(time.time()):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token muddati tugagan")
    if data.get("typ") != expected_type:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token turi mos emas")
    return data


def create_access_token(user_id: int, username: str, role: str, jti: str | None = None) -> str:
    now = int(time.time())
    return _sign_jwt(
        {
            "typ": "access",
            "sub": str(user_id),
            "username": username,
            "role": role,
            "jti": jti or secrets.token_urlsafe(16),
            "iat": now,
            "exp": now + ACCESS_TOKEN_TTL_SECONDS,
        }
    )


def create_2fa_challenge_token(user_id: int) -> str:
    now = int(time.time())
    return _sign_jwt(
        {
            "typ": "2fa_challenge",
            "sub": str(user_id),
            "jti": secrets.token_urlsafe(12),
            "iat": now,
            "exp": now + CHALLENGE_TOKEN_TTL_SECONDS,
        }
    )


def parse_device_label(request: Request | None) -> tuple[str, str]:
    if not request:
        return "API Client", "127.0.0.1"
    ip = request.client.host if request.client else "unknown"
    ua = request.headers.get("user-agent", "Unknown Browser")
    if "Mobile" in ua or "Android" in ua or "Capacitor" in ua:
        device = "Android / Mobile App"
    elif "Edg" in ua:
        device = "Microsoft Edge"
    elif "Chrome" in ua:
        device = "Google Chrome"
    elif "Firefox" in ua:
        device = "Mozilla Firefox"
    elif "Safari" in ua:
        device = "Safari"
    else:
        device = ua[:40]
    return device, ip


def log_security_event(
    conn,
    event_type: str,
    user_id: int | None = None,
    username: str = "",
    ip_address: str = "",
    user_agent: str = "",
    detail: str = "",
) -> None:
    conn.execute(
        """
        INSERT INTO security_logs (user_id, username, event_type, ip_address, user_agent, detail)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (user_id, username, event_type, ip_address, user_agent[:180], detail[:200]),
    )


def check_rate_limit(rate_key: str) -> None:
    now = int(time.time())
    with db_session() as conn:
        row = conn.execute(
            "SELECT attempts, locked_until FROM auth_rate_limits WHERE rate_key = ?",
            (rate_key,),
        ).fetchone()
        if row and row["locked_until"] > now:
            retry_after = row["locked_until"] - now
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail=f"Juda ko‘p xato urinish. {retry_after} soniyadan keyin urinib ko‘ring.",
                headers={"Retry-After": str(retry_after)},
            )


def _record_failed_attempt_with_conn(conn: Any, rate_key: str, now: int) -> None:
    row = conn.execute(
        "SELECT attempts, updated_at FROM auth_rate_limits WHERE rate_key = ?",
        (rate_key,),
    ).fetchone()
    attempts = 1
    if row and (now - row["updated_at"]) < 900:
        attempts = row["attempts"] + 1
    locked_until = (now + LOCKOUT_SECONDS) if attempts >= MAX_LOGIN_FAILURES else 0
    conn.execute(
        """
        INSERT INTO auth_rate_limits (rate_key, attempts, locked_until, updated_at)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(rate_key) DO UPDATE SET
            attempts = excluded.attempts,
            locked_until = excluded.locked_until,
            updated_at = excluded.updated_at
        """,
        (rate_key, attempts, locked_until, now),
    )


def record_failed_attempt(rate_key: str, conn: Any | None = None) -> None:
    now = int(time.time())
    if conn is not None:
        _record_failed_attempt_with_conn(conn, rate_key, now)
        return
    with db_session() as own_conn:
        _record_failed_attempt_with_conn(own_conn, rate_key, now)


def reset_rate_limit(rate_key: str, conn: Any | None = None) -> None:
    if conn is not None:
        conn.execute("DELETE FROM auth_rate_limits WHERE rate_key = ?", (rate_key,))
        return
    with db_session() as own_conn:
        own_conn.execute("DELETE FROM auth_rate_limits WHERE rate_key = ?", (rate_key,))


def issue_session_tokens(
    conn,
    user: dict[str, Any],
    device_label: str,
    ip_address: str,
) -> dict[str, Any]:
    jti = secrets.token_urlsafe(18)
    raw_refresh = secrets.token_urlsafe(36)
    refresh_hash = hash_token_secret(raw_refresh)
    expires_at = int(time.time()) + REFRESH_TOKEN_TTL_SECONDS

    conn.execute(
        """
        INSERT INTO user_sessions (user_id, jti, refresh_token_hash, device_label, ip_address, expires_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (user["id"], jti, refresh_hash, device_label, ip_address, expires_at),
    )

    access_token = create_access_token(user["id"], user["username"], user["role"], jti=jti)
    return {
        "access_token": access_token,
        "refresh_token": raw_refresh,
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_TTL_SECONDS,
    }


# --- Pure-Python RFC 6238 TOTP (Google Authenticator / Authy compatible) ---
def generate_totp_secret() -> str:
    return base64.b32encode(secrets.token_bytes(20)).decode("ascii").rstrip("=")


def _totp_at(secret_b32: str, counter: int) -> str:
    padded = secret_b32.upper() + "=" * (-len(secret_b32) % 8)
    key = base64.b32decode(padded)
    msg = struct.pack(">Q", counter)
    hmac_digest = hmac.new(key, msg, hashlib.sha1).digest()
    offset = hmac_digest[-1] & 0x0F
    code_int = struct.unpack(">I", hmac_digest[offset : offset + 4])[0] & 0x7FFFFFFF
    return f"{code_int % 1_000_000:06d}"


def verify_totp_code(secret_b32: str, code: str, window: int = 1) -> bool:
    clean = re.sub(r"\s+", "", code)
    if not clean.isdigit() or len(clean) != 6 or not secret_b32:
        return False
    step = int(time.time()) // 30
    for delta in range(-window, window + 1):
        if hmac.compare_digest(_totp_at(secret_b32, step + delta), clean):
            return True
    return False


def build_otpauth_uri(username: str, secret_b32: str, issuer: str = "LinguaPeak") -> str:
    label = quote(f"{issuer}:{username}")
    return f"otpauth://totp/{label}?secret={secret_b32}&issuer={quote(issuer)}&digits=6&period=30"


def generate_recovery_codes(count: int = 8) -> tuple[list[str], list[str]]:
    raw_codes = [f"{secrets.token_hex(2).upper()}-{secrets.token_hex(2).upper()}" for _ in range(count)]
    hashed = [hash_token_secret(c) for c in raw_codes]
    return raw_codes, hashed


def _fetch_user_and_validate_session(user_id: int, jti: str) -> dict[str, Any] | None:
    now = int(time.time())
    with db_session() as conn:
        sess = conn.execute(
            "SELECT id, revoked, expires_at FROM user_sessions WHERE user_id = ? AND jti = ?",
            (user_id, jti),
        ).fetchone()
        if not sess or sess["revoked"] or sess["expires_at"] < now:
            return None
        row = conn.execute(
            """
            SELECT id, username, full_name, role, target_level, telegram_handle,
                   xp, streak_days, totp_enabled, created_at
            FROM users WHERE id = ?
            """,
            (user_id,),
        ).fetchone()
        if not row:
            return None
        conn.execute("UPDATE user_sessions SET last_used_at = datetime('now') WHERE id = ?", (sess["id"],))
        user_dict = dict(row)
        user_dict["current_jti"] = jti
        user_dict["totp_enabled"] = bool(user_dict.get("totp_enabled"))
        return user_dict


def get_optional_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict[str, Any] | None:
    if not credentials:
        return None
    try:
        payload = decode_jwt(credentials.credentials, expected_type="access")
    except HTTPException:
        return None
    return _fetch_user_and_validate_session(int(payload["sub"]), payload["jti"])


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> dict[str, Any]:
    if not credentials:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Tizimga kirish talab qilinadi")
    payload = decode_jwt(credentials.credentials, expected_type="access")
    user = _fetch_user_and_validate_session(int(payload["sub"]), payload["jti"])
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Sessiya tugagan yoki bekor qilingan")
    return user


def require_admin(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    if user.get("role") != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin huquqi talab qilinadi")
    return user
