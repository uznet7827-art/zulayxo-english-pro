from __future__ import annotations

import hashlib
import hmac
import json
import os
import secrets
import time
from urllib.parse import parse_qsl

from fastapi import APIRouter, Depends, HTTPException, Request, status

from ..auth import (
    build_otpauth_uri,
    check_rate_limit,
    create_2fa_challenge_token,
    decode_jwt,
    dummy_password_check,
    generate_recovery_codes,
    generate_totp_secret,
    get_current_user,
    hash_password,
    hash_token_secret,
    issue_session_tokens,
    log_security_event,
    parse_device_label,
    record_failed_attempt,
    reset_rate_limit,
    validate_password_strength,
    verify_password,
    verify_totp_code,
)
from ..bot.config import get_bot_settings
from ..database import db_session
from ..schemas import (
    ChangePasswordRequest,
    LoginRequest,
    RefreshTokenRequest,
    RegisterRequest,
    TelegramMagicLoginRequest,
    TelegramOtpRequest,
    TelegramOtpVerifyRequest,
    TelegramWebAppLoginRequest,
    TwoFactorDisableRequest,
    TwoFactorLoginRequest,
    TwoFactorVerifySetupRequest,
)

router = APIRouter(prefix="/api/auth", tags=["auth"])


def _user_payload(row_dict: dict) -> dict:
    return {
        "id": row_dict["id"],
        "username": row_dict["username"],
        "full_name": row_dict["full_name"],
        "role": row_dict["role"],
        "target_level": row_dict["target_level"],
        "telegram_handle": row_dict["telegram_handle"],
        "xp": row_dict["xp"],
        "streak_days": row_dict["streak_days"],
        "totp_enabled": bool(row_dict.get("totp_enabled", 0)),
    }


def _consume_2fa_or_recovery(conn, user_row: dict, raw_code: str) -> bool:
    if verify_totp_code(user_row["totp_secret"] or "", raw_code):
        return True
    clean_recovery = raw_code.strip().upper()
    hashed_target = hash_token_secret(clean_recovery)
    stored_codes = json.loads(user_row["recovery_codes_json"] or "[]")
    if hashed_target in stored_codes:
        remaining = [c for c in stored_codes if c != hashed_target]
        conn.execute(
            "UPDATE users SET recovery_codes_json = ? WHERE id = ?",
            (json.dumps(remaining), user_row["id"]),
        )
        return True
    return False


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(req: RegisterRequest, request: Request):
    username = req.username.strip().lower()
    device_label, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    check_rate_limit(f"reg:{ip}")
    validate_password_strength(req.password, username)

    error: HTTPException | None = None
    row: dict | None = None
    tokens: dict | None = None

    with db_session() as conn:
        exists = conn.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
        if exists:
            record_failed_attempt(f"reg:{ip}", conn=conn)
            error = HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Bu username allaqachon band")
        else:
            cursor = conn.execute(
                """
                INSERT INTO users (username, full_name, role, target_level, password_hash, xp, streak_days)
                VALUES (?, ?, 'student', ?, ?, 50, 1)
                """,
                (username, req.full_name.strip(), req.target_level.strip(), hash_password(req.password)),
            )
            user_id = cursor.lastrowid
            row = dict(
                conn.execute(
                    """
                    SELECT id, username, full_name, role, target_level, telegram_handle, xp, streak_days, totp_enabled
                    FROM users WHERE id = ?
                    """,
                    (user_id,),
                ).fetchone()
            )
            tokens = issue_session_tokens(conn, row, device_label, ip)
            log_security_event(conn, "register", user_id=row["id"], username=username, ip_address=ip, user_agent=ua, detail="Yangi hisob yaratildi")

    if error is not None:
        raise error
    return {**tokens, "user": _user_payload(row)}


@router.post("/login")
def login(req: LoginRequest, request: Request):
    username = req.username.strip().lower()
    device_label, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    rate_key = f"login:{ip}:{username}"
    check_rate_limit(rate_key)

    error: HTTPException | None = None
    challenge_resp: dict | None = None
    tokens: dict | None = None
    user_dict: dict | None = None

    with db_session() as conn:
        row = conn.execute(
            """
            SELECT id, username, full_name, role, target_level, telegram_handle,
                   password_hash, xp, streak_days, totp_enabled
            FROM users WHERE username = ?
            """,
            (username,),
        ).fetchone()

        if not row:
            dummy_password_check(req.password)
            record_failed_attempt(rate_key, conn=conn)
            log_security_event(conn, "login_failed", username=username, ip_address=ip, user_agent=ua, detail="Noma'lum username")
            error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Login yoki parol noto‘g‘ri")
        else:
            user_dict = dict(row)
            valid, needs_rehash = verify_password(req.password, user_dict["password_hash"])
            if not valid:
                record_failed_attempt(rate_key, conn=conn)
                log_security_event(conn, "login_failed", user_id=user_dict["id"], username=username, ip_address=ip, user_agent=ua, detail="Noto‘g‘ri parol")
                error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Login yoki parol noto‘g‘ri")
            else:
                if needs_rehash:
                    conn.execute(
                        "UPDATE users SET password_hash = ? WHERE id = ?",
                        (hash_password(req.password), user_dict["id"]),
                    )

                reset_rate_limit(rate_key, conn=conn)

                if user_dict.get("totp_enabled"):
                    challenge_token = create_2fa_challenge_token(user_dict["id"])
                    log_security_event(conn, "2fa_challenge", user_id=user_dict["id"], username=username, ip_address=ip, user_agent=ua, detail="2FA kodi so‘raldi")
                    challenge_resp = {
                        "requires_2fa": True,
                        "challenge_token": challenge_token,
                        "username": username,
                    }
                else:
                    tokens = issue_session_tokens(conn, user_dict, device_label, ip)
                    log_security_event(conn, "login_success", user_id=user_dict["id"], username=username, ip_address=ip, user_agent=ua, detail=device_label)

    if error is not None:
        raise error
    if challenge_resp is not None:
        return challenge_resp
    return {**tokens, "requires_2fa": False, "user": _user_payload(user_dict)}


@router.post("/login/2fa")
def login_2fa(req: TwoFactorLoginRequest, request: Request):
    device_label, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    rate_key = f"2fa:{ip}"
    check_rate_limit(rate_key)

    payload = decode_jwt(req.challenge_token, expected_type="2fa_challenge")
    user_id = int(payload["sub"])

    error: HTTPException | None = None
    tokens: dict | None = None
    user_dict: dict | None = None

    with db_session() as conn:
        row = conn.execute(
            """
            SELECT id, username, full_name, role, target_level, telegram_handle,
                   xp, streak_days, totp_secret, totp_enabled, recovery_codes_json
            FROM users WHERE id = ?
            """,
            (user_id,),
        ).fetchone()
        if not row or not row["totp_enabled"]:
            error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="2FA sessiyasi yaroqsiz")
        else:
            user_dict = dict(row)
            if not _consume_2fa_or_recovery(conn, user_dict, req.code):
                record_failed_attempt(rate_key, conn=conn)
                log_security_event(conn, "2fa_failed", user_id=user_id, username=user_dict["username"], ip_address=ip, user_agent=ua, detail="Xato 2FA kodi")
                error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="2FA kodi noto‘g‘ri")
            else:
                reset_rate_limit(rate_key, conn=conn)
                tokens = issue_session_tokens(conn, user_dict, device_label, ip)
                log_security_event(conn, "login_2fa_success", user_id=user_id, username=user_dict["username"], ip_address=ip, user_agent=ua, detail=device_label)

    if error is not None:
        raise error
    return {**tokens, "user": _user_payload(user_dict)}


@router.post("/refresh")
def refresh_tokens(req: RefreshTokenRequest, request: Request):
    device_label, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    refresh_hash = hash_token_secret(req.refresh_token)
    now = int(time.time())

    error: HTTPException | None = None
    tokens: dict | None = None
    user_dict: dict | None = None

    with db_session() as conn:
        sess = conn.execute(
            "SELECT id, user_id, revoked, expires_at FROM user_sessions WHERE refresh_token_hash = ?",
            (refresh_hash,),
        ).fetchone()
        if not sess:
            error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token topilmadi")
        elif sess["revoked"]:
            # Replay attack detected: revoke all sessions for this user immediately
            conn.execute("UPDATE user_sessions SET revoked = 1 WHERE user_id = ?", (sess["user_id"],))
            log_security_event(
                conn,
                "token_reuse_detected",
                user_id=sess["user_id"],
                ip_address=ip,
                user_agent=ua,
                detail="Eski refresh token qayta ishlatildi; barcha sessiyalar bloklandi",
            )
            error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Xavfsizlik: sessiya bekor qilindi")
        elif sess["expires_at"] < now:
            conn.execute("UPDATE user_sessions SET revoked = 1 WHERE id = ?", (sess["id"],))
            error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Sessiya muddati tugagan")
        else:
            user_row = conn.execute(
                """
                SELECT id, username, full_name, role, target_level, telegram_handle, xp, streak_days, totp_enabled
                FROM users WHERE id = ?
                """,
                (sess["user_id"],),
            ).fetchone()
            if not user_row:
                error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Foydalanuvchi topilmadi")
            else:
                user_dict = dict(user_row)
                conn.execute("UPDATE user_sessions SET revoked = 1 WHERE id = ?", (sess["id"],))
                tokens = issue_session_tokens(conn, user_dict, device_label, ip)

    if error is not None:
        raise error
    return {**tokens, "user": _user_payload(user_dict)}


@router.post("/logout")
def logout(request: Request, user: dict = Depends(get_current_user)):
    _, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    with db_session() as conn:
        conn.execute(
            "UPDATE user_sessions SET revoked = 1 WHERE user_id = ? AND jti = ?",
            (user["id"], user["current_jti"]),
        )
        log_security_event(conn, "logout", user_id=user["id"], username=user["username"], ip_address=ip, user_agent=ua, detail="Hisobdan chiqildi")
    return {"logged_out": True}


@router.post("/logout-all")
def logout_all(request: Request, user: dict = Depends(get_current_user)):
    _, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    with db_session() as conn:
        conn.execute("UPDATE user_sessions SET revoked = 1 WHERE user_id = ?", (user["id"],))
        log_security_event(conn, "logout_all", user_id=user["id"], username=user["username"], ip_address=ip, user_agent=ua, detail="Barcha qurilmalardan chiqildi")
    return {"logged_out_all": True}


@router.get("/sessions")
def list_sessions_and_logs(user: dict = Depends(get_current_user)):
    now = int(time.time())
    with db_session() as conn:
        sess_rows = conn.execute(
            """
            SELECT id, jti, device_label, ip_address, created_at, last_used_at, expires_at
            FROM user_sessions
            WHERE user_id = ? AND revoked = 0 AND expires_at > ?
            ORDER BY id DESC
            """,
            (user["id"], now),
        ).fetchall()
        sessions = []
        for s in sess_rows:
            sd = dict(s)
            sd["is_current"] = sd.pop("jti") == user["current_jti"]
            sessions.append(sd)

        logs = [
            dict(r)
            for r in conn.execute(
                """
                SELECT id, event_type, ip_address, detail, created_at
                FROM security_logs
                WHERE user_id = ?
                ORDER BY id DESC
                LIMIT 12
                """,
                (user["id"],),
            ).fetchall()
        ]
    return {"sessions": sessions, "security_logs": logs}


@router.delete("/sessions/{session_id}")
def revoke_session(session_id: int, request: Request, user: dict = Depends(get_current_user)):
    _, ip = parse_device_label(request)
    with db_session() as conn:
        res = conn.execute(
            "UPDATE user_sessions SET revoked = 1 WHERE id = ? AND user_id = ?",
            (session_id, user["id"]),
        )
        if res.rowcount == 0:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sessiya topilmadi")
        log_security_event(conn, "session_revoked", user_id=user["id"], username=user["username"], ip_address=ip, detail=f"Sessiya #{session_id} yopildi")
    return {"revoked": True, "id": session_id}


@router.post("/change-password")
def change_password(req: ChangePasswordRequest, request: Request, user: dict = Depends(get_current_user)):
    _, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    validate_password_strength(req.new_password, user["username"])

    error: HTTPException | None = None
    with db_session() as conn:
        row = conn.execute("SELECT password_hash FROM users WHERE id = ?", (user["id"],)).fetchone()
        if not row:
            error = HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Foydalanuvchi topilmadi")
        else:
            valid, _ = verify_password(req.current_password, row["password_hash"])
            if not valid:
                log_security_event(conn, "password_change_failed", user_id=user["id"], username=user["username"], ip_address=ip, user_agent=ua, detail="Joriy parol xato")
                error = HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Joriy parol noto‘g‘ri")
            else:
                conn.execute(
                    "UPDATE users SET password_hash = ?, password_changed_at = datetime('now') WHERE id = ?",
                    (hash_password(req.new_password), user["id"]),
                )
                # Revoke all OTHER active sessions immediately
                conn.execute(
                    "UPDATE user_sessions SET revoked = 1 WHERE user_id = ? AND jti != ?",
                    (user["id"], user["current_jti"]),
                )
                log_security_event(conn, "password_changed", user_id=user["id"], username=user["username"], ip_address=ip, user_agent=ua, detail="Parol yangilandi, boshqa sessiyalar yopildi")

    if error is not None:
        raise error
    return {"changed": True}


@router.post("/2fa/setup")
def setup_2fa(user: dict = Depends(get_current_user)):
    secret = generate_totp_secret()
    uri = build_otpauth_uri(user["username"], secret)
    with db_session() as conn:
        conn.execute("UPDATE users SET totp_secret = ? WHERE id = ?", (secret, user["id"]))
    return {"secret": secret, "otpauth_uri": uri}


@router.post("/2fa/enable")
def enable_2fa(req: TwoFactorVerifySetupRequest, request: Request, user: dict = Depends(get_current_user)):
    _, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    with db_session() as conn:
        row = conn.execute("SELECT totp_secret FROM users WHERE id = ?", (user["id"],)).fetchone()
        if not row or not row["totp_secret"]:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Avval 2FA sozlashni boshlang")
        if not verify_totp_code(row["totp_secret"], req.code):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="6 xonali Authenticator kodi noto‘g‘ri")

        raw_codes, hashed_codes = generate_recovery_codes(8)
        conn.execute(
            "UPDATE users SET totp_enabled = 1, recovery_codes_json = ? WHERE id = ?",
            (json.dumps(hashed_codes), user["id"]),
        )
        log_security_event(conn, "2fa_enabled", user_id=user["id"], username=user["username"], ip_address=ip, user_agent=ua, detail="TOTP 2FA yoqildi")

    return {"totp_enabled": True, "recovery_codes": raw_codes}


@router.post("/2fa/disable")
def disable_2fa(req: TwoFactorDisableRequest, request: Request, user: dict = Depends(get_current_user)):
    _, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    with db_session() as conn:
        row = conn.execute(
            "SELECT id, username, password_hash, totp_secret, totp_enabled, recovery_codes_json FROM users WHERE id = ?",
            (user["id"],),
        ).fetchone()
        if not row or not row["totp_enabled"]:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="2FA faol emas")
        valid_pw, _ = verify_password(req.password, row["password_hash"])
        if not valid_pw or not _consume_2fa_or_recovery(conn, dict(row), req.code):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Parol yoki 2FA kodi noto‘g‘ri")

        conn.execute(
            "UPDATE users SET totp_enabled = 0, totp_secret = '', recovery_codes_json = '[]' WHERE id = ?",
            (user["id"],),
        )
        log_security_event(conn, "2fa_disabled", user_id=user["id"], username=user["username"], ip_address=ip, user_agent=ua, detail="TOTP 2FA o‘chirildi")

    return {"totp_enabled": False}


@router.post("/telegram/request")
def request_telegram_otp(req: TelegramOtpRequest, request: Request):
    _, ip = parse_device_label(request)
    check_rate_limit(f"tg_req:{ip}")

    handle = req.telegram_handle.strip().lower()
    if not handle.startswith("@"):
        handle = f"@{handle}"
    code = f"{secrets.randbelow(900000) + 100000}"
    code_hash = hash_token_secret(f"{handle}:{code}")
    expires_at = int(time.time()) + 180  # 3 minutes strict TTL

    with db_session() as conn:
        conn.execute("DELETE FROM telegram_otps WHERE telegram_handle = ?", (handle,))
        conn.execute(
            "INSERT INTO telegram_otps (code_hash, telegram_handle, full_name, failed_attempts, expires_at, used) VALUES (?, ?, ?, 0, ?, 0)",
            (code_hash, handle, req.full_name.strip(), expires_at),
        )

    allow_preview = os.environ.get("ALLOW_TELEGRAM_PREVIEW_OTP", "true").lower() == "true"
    resp = {
        "message": "Bir martalik xavfsiz kod yaratildi (3 daqiqa amal qiladi)",
        "telegram_handle": handle,
        "expires_in_seconds": 180,
    }
    if allow_preview:
        resp["demo_code"] = code
    return resp


def _find_or_create_tg_user(
    conn,
    handle: str,
    full_name: str,
    tg_id: int | None = None,
) -> dict:
    clean = handle.strip().lstrip("@").lower()
    norm_handle = f"@{clean}" if clean else (f"@tg_{tg_id}" if tg_id else "@telegram_user")
    default_username = f"tg_{clean or (str(tg_id) if tg_id else 'user')}"[:40]

    user_row = None
    if tg_id:
        linked = conn.execute("SELECT linked_user_id FROM tg_users WHERE tg_id = ?", (tg_id,)).fetchone()
        if linked and linked["linked_user_id"]:
            user_row = conn.execute(
                """
                SELECT id, username, full_name, role, target_level, telegram_handle, xp, streak_days, totp_enabled
                FROM users WHERE id = ?
                """,
                (linked["linked_user_id"],),
            ).fetchone()

    if not user_row:
        user_row = conn.execute(
            """
            SELECT id, username, full_name, role, target_level, telegram_handle, xp, streak_days, totp_enabled
            FROM users WHERE username = ? OR LOWER(telegram_handle) = ?
            """,
            (default_username, norm_handle),
        ).fetchone()

    if not user_row:
        uid = conn.execute(
            """
            INSERT INTO users (username, full_name, role, target_level, telegram_handle, password_hash, xp, streak_days)
            VALUES (?, ?, 'student', 'IELTS 7.0', ?, ?, 100, 1)
            """,
            (default_username, full_name[:80], norm_handle, hash_password(secrets.token_urlsafe(24))),
        ).lastrowid
        user_row = conn.execute(
            """
            SELECT id, username, full_name, role, target_level, telegram_handle, xp, streak_days, totp_enabled
            FROM users WHERE id = ?
            """,
            (uid,),
        ).fetchone()

    user_dict = dict(user_row)
    if tg_id:
        conn.execute("UPDATE tg_users SET linked_user_id = ? WHERE tg_id = ?", (user_dict["id"], tg_id))
    return user_dict


@router.post("/telegram/verify")
def verify_telegram_otp(req: TelegramOtpVerifyRequest, request: Request):
    device_label, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    handle = req.telegram_handle.strip().lower()
    if not handle.startswith("@"):
        handle = f"@{handle}"

    rate_key = f"tg_verify:{ip}:{handle}"
    check_rate_limit(rate_key)

    code = req.code.strip()
    expected_hash = hash_token_secret(f"{handle}:{code}")
    now = int(time.time())

    error: HTTPException | None = None
    tokens: dict | None = None
    user_dict: dict | None = None

    with db_session() as conn:
        otp_row = conn.execute(
            "SELECT code_hash, telegram_handle, full_name, failed_attempts, expires_at, used FROM telegram_otps WHERE telegram_handle = ?",
            (handle,),
        ).fetchone()
        if not otp_row or otp_row["used"] or otp_row["expires_at"] < now:
            record_failed_attempt(rate_key, conn=conn)
            error = HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Kod noto‘g‘ri yoki muddati tugagan")
        elif not secrets.compare_digest(otp_row["code_hash"], expected_hash):
            fails = otp_row["failed_attempts"] + 1
            if fails >= 5:
                conn.execute("UPDATE telegram_otps SET used = 1, failed_attempts = ? WHERE code_hash = ?", (fails, otp_row["code_hash"]))
            else:
                conn.execute("UPDATE telegram_otps SET failed_attempts = ? WHERE code_hash = ?", (fails, otp_row["code_hash"]))
            record_failed_attempt(rate_key, conn=conn)
            error = HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Kod noto‘g‘ri")
        else:
            conn.execute("UPDATE telegram_otps SET used = 1 WHERE code_hash = ?", (otp_row["code_hash"],))
            reset_rate_limit(rate_key, conn=conn)
            user_dict = _find_or_create_tg_user(conn, handle, otp_row["full_name"])
            tokens = issue_session_tokens(conn, user_dict, device_label, ip)
            log_security_event(conn, "telegram_login", user_id=user_dict["id"], username=user_dict["username"], ip_address=ip, user_agent=ua, detail=handle)

    if error is not None:
        raise error
    return {**tokens, "user": _user_payload(user_dict)}


@router.post("/telegram/magic")
def verify_telegram_magic(req: TelegramMagicLoginRequest, request: Request):
    device_label, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")
    rate_key = f"tg_magic:{ip}"
    check_rate_limit(rate_key)

    token_hash = hash_token_secret(req.token.strip())
    now = int(time.time())
    error: HTTPException | None = None
    tokens: dict | None = None
    user_dict: dict | None = None

    with db_session() as conn:
        row = conn.execute(
            "SELECT token_hash, tg_id, tg_handle, full_name, expires_at, used FROM tg_magic_logins WHERE token_hash = ?",
            (token_hash,),
        ).fetchone()
        if not row or row["used"] or row["expires_at"] < now:
            record_failed_attempt(rate_key, conn=conn)
            error = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Kirish havolasi eskirgan yoki ishlatilgan")
        else:
            conn.execute("UPDATE tg_magic_logins SET used = 1 WHERE token_hash = ?", (row["token_hash"],))
            reset_rate_limit(rate_key, conn=conn)
            user_dict = _find_or_create_tg_user(conn, row["tg_handle"], row["full_name"], tg_id=row["tg_id"])
            tokens = issue_session_tokens(conn, user_dict, device_label, ip)
            log_security_event(conn, "telegram_magic_login", user_id=user_dict["id"], username=user_dict["username"], ip_address=ip, user_agent=ua, detail=row["tg_handle"])

    if error is not None:
        raise error
    return {**tokens, "user": _user_payload(user_dict)}


@router.post("/telegram/webapp")
def verify_telegram_webapp(req: TelegramWebAppLoginRequest, request: Request):
    bot_token = get_bot_settings().token
    if not bot_token:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="Telegram bot tokeni sozlanmagan")

    pairs = dict(parse_qsl(req.init_data, keep_blank_values=True))
    received_hash = pairs.pop("hash", "")
    if not received_hash:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Telegram WebApp imzosi topilmadi")

    auth_date = int(pairs.get("auth_date", "0") or 0)
    if abs(int(time.time()) - auth_date) > 86400:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Telegram sessiyasi eskirgan")

    check_string = "\n".join(f"{k}={v}" for k, v in sorted(pairs.items()))
    secret_key = hmac.new(b"WebAppData", bot_token.encode("utf-8"), hashlib.sha256).digest()
    calc_hash = hmac.new(secret_key, check_string.encode("utf-8"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(calc_hash, received_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Telegram WebApp imzosi noto‘g‘ri")

    tg_user = json.loads(pairs.get("user", "{}") or "{}")
    tg_id = int(tg_user.get("id", 0) or 0)
    if not tg_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Telegram foydalanuvchi ID si topilmadi")

    username = (tg_user.get("username") or f"tg_{tg_id}").strip()
    full_name = f"{tg_user.get('first_name', '')} {tg_user.get('last_name', '')}".strip() or "Telegram Student"
    device_label, ip = parse_device_label(request)
    ua = request.headers.get("user-agent", "")

    with db_session() as conn:
        user_dict = _find_or_create_tg_user(conn, f"@{username}", full_name, tg_id=tg_id)
        tokens = issue_session_tokens(conn, user_dict, f"Telegram Mini App ({device_label})", ip)
        log_security_event(conn, "telegram_webapp_login", user_id=user_dict["id"], username=user_dict["username"], ip_address=ip, user_agent=ua, detail=f"tg_id={tg_id}")

    return {**tokens, "user": _user_payload(user_dict)}


@router.get("/me")
def get_me(user: dict = Depends(get_current_user)):
    return {"user": _user_payload(user)}
