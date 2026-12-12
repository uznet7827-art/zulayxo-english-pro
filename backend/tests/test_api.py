from __future__ import annotations

import time
import pytest
from fastapi.testclient import TestClient

from app import config
from app.auth import _totp_at
from app.main import app


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_PATH", tmp_path / "test_ielts.db")
    with TestClient(app) as test_client:
        yield test_client


def _auth_header(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_health_security_headers_and_courses(client: TestClient):
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.headers.get("x-content-type-options") == "nosniff"
    assert res.headers.get("x-frame-options") == "DENY"

    courses_res = client.get("/api/courses")
    assert courses_res.status_code == 200
    assert len(courses_res.json()["courses"]) == 3


def test_password_policy_refresh_rotation_and_theft_detection(client: TestClient):
    # Weak password rejected
    weak = client.post(
        "/api/auth/register",
        json={"username": "dilshod", "full_name": "Dilshod", "password": "password123"},
    )
    assert weak.status_code == 400

    # Strong password succeeds
    reg = client.post(
        "/api/auth/register",
        json={"username": "dilshod", "full_name": "Dilshod T", "password": "StrongPass#2026"},
    )
    assert reg.status_code == 201
    access_1 = reg.json()["access_token"]
    refresh_1 = reg.json()["refresh_token"]

    me = client.get("/api/auth/me", headers=_auth_header(access_1))
    assert me.status_code == 200
    assert "no-store" in me.headers.get("cache-control", "")

    # Refresh token rotation
    ref = client.post("/api/auth/refresh", json={"refresh_token": refresh_1})
    assert ref.status_code == 200
    access_2 = ref.json()["access_token"]
    refresh_2 = ref.json()["refresh_token"]
    assert refresh_2 != refresh_1

    # Replaying rotated old refresh_1 triggers theft detection -> revokes all sessions
    replay = client.post("/api/auth/refresh", json={"refresh_token": refresh_1})
    assert replay.status_code == 401
    still_valid = client.get("/api/auth/me", headers=_auth_header(access_2))
    assert still_valid.status_code == 401


def test_brute_force_lockout_and_telegram_handle_binding(client: TestClient):
    for _ in range(5):
        r = client.post("/api/auth/login", json={"username": "student", "password": "wrong_password"})
        assert r.status_code == 401

    locked = client.post("/api/auth/login", json={"username": "student", "password": "student123"})
    assert locked.status_code == 429

    # Telegram OTP bound strictly to handle
    otp_req = client.post(
        "/api/auth/telegram/request",
        json={"telegram_handle": "@dilshod_uz", "full_name": "Dilshod TG"},
    )
    assert otp_req.status_code == 200
    code = otp_req.json()["demo_code"]

    wrong_handle = client.post(
        "/api/auth/telegram/verify",
        json={"telegram_handle": "@other_user", "code": code},
    )
    assert wrong_handle.status_code == 400

    ok_verify = client.post(
        "/api/auth/telegram/verify",
        json={"telegram_handle": "@dilshod_uz", "code": code},
    )
    assert ok_verify.status_code == 200
    assert ok_verify.json()["user"]["telegram_handle"] == "@dilshod_uz"


def test_totp_2fa_setup_login_recovery_and_password_change(client: TestClient):
    reg = client.post(
        "/api/auth/register",
        json={"username": "secuser", "full_name": "Security User", "password": "MySecurePass#99"},
    )
    assert reg.status_code == 201
    token = reg.json()["access_token"]
    headers = _auth_header(token)

    # Setup & Enable 2FA
    setup = client.post("/api/auth/2fa/setup", headers=headers).json()
    totp_code = _totp_at(setup["secret"], int(time.time()) // 30)
    en = client.post("/api/auth/2fa/enable", json={"code": totp_code}, headers=headers)
    assert en.status_code == 200
    recovery_codes = en.json()["recovery_codes"]
    assert len(recovery_codes) == 8

    # Login now requires 2FA challenge
    login_step1 = client.post(
        "/api/auth/login",
        json={"username": "secuser", "password": "MySecurePass#99"},
    )
    assert login_step1.status_code == 200
    assert login_step1.json()["requires_2fa"] is True
    challenge = login_step1.json()["challenge_token"]

    # Verify with one-time recovery code
    login_step2 = client.post(
        "/api/auth/login/2fa",
        json={"challenge_token": challenge, "code": recovery_codes[0]},
    )
    assert login_step2.status_code == 200
    second_session_token = login_step2.json()["access_token"]

    # Change password from session 2 -> invalidates session 1!
    ch = client.post(
        "/api/auth/change-password",
        json={"current_password": "MySecurePass#99", "new_password": "BrandNewPass#2027"},
        headers=_auth_header(second_session_token),
    )
    assert ch.status_code == 200
    assert client.get("/api/auth/me", headers=headers).status_code == 401
    assert client.get("/api/auth/me", headers=_auth_header(second_session_token)).status_code == 200

    # Sessions & logs visible
    sess_res = client.get("/api/auth/sessions", headers=_auth_header(second_session_token))
    assert sess_res.status_code == 200
    assert len(sess_res.json()["sessions"]) == 1
    assert len(sess_res.json()["security_logs"]) >= 3


def test_unit_quiz_flashcard_mock_search_and_admin(client: TestClient):
    login = client.post("/api/auth/login", json={"username": "student", "password": "student123"})
    assert login.status_code == 200
    headers = _auth_header(login.json()["access_token"])

    unit = client.get("/api/units/1", headers=headers).json()["unit"]
    word_id = unit["vocabulary"][0]["id"]
    assert client.post("/api/flashcards/mastery", json={"word_id": word_id, "status": "mastered"}, headers=headers).status_code == 200

    answers = {str(q["id"]): q["correct_index"] for q in unit["questions"]}
    sub_res = client.post("/api/units/1/submit", json={"answers": answers}, headers=headers)
    assert sub_res.status_code == 200
    assert sub_res.json()["completed"] is True

    mocks = client.get("/api/mocks").json()["mocks"]
    mock_id = mocks[0]["id"]
    mock_detail = client.get(f"/api/mocks/{mock_id}").json()["mock"]
    mock_sub = client.post(
        f"/api/mocks/{mock_id}/submit",
        json={"answers": {str(q["id"]): 1 for q in mock_detail["questions"]}, "duration_seconds": 90},
        headers=headers,
    )
    assert mock_sub.status_code == 200
    assert len(client.get("/api/attempts", headers=headers).json()["attempts"]) == 1

    assert len(client.get("/api/search", params={"q": "feasible"}).json()["vocabulary"]) >= 1
    assert client.get("/api/admin/stats", headers=headers).status_code == 403

    admin_token = client.post("/api/auth/login", json={"username": "admin", "password": "admin123"}).json()["access_token"]
    assert client.get("/api/admin/stats", headers=_auth_header(admin_token)).status_code == 200


def test_dictionary_normalize_and_validation(client: TestClient):
    from app.routers.dictionary import _normalize_entry

    assert client.get("/api/dictionary/12345").status_code == 400
    normalized = _normalize_entry(
        {
            "word": "mitigate",
            "phonetic": "/ˈmɪt.ɪ.ɡeɪt/",
            "phonetics": [{"audio": "https://api.dictionaryapi.dev/media/pronunciations/en/mitigate-us.mp3"}],
            "meanings": [
                {
                    "partOfSpeech": "verb",
                    "synonyms": ["alleviate"],
                    "definitions": [{"definition": "To make less severe.", "example": "Mitigate risk."}],
                }
            ],
        }
    )
    assert normalized["word"] == "mitigate"
    assert normalized["audio_url"].endswith(".mp3")
