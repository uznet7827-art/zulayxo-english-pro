from __future__ import annotations

from pydantic import BaseModel, Field


class RegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=40, pattern=r"^[a-zA-Z0-9_.-]+$")
    full_name: str = Field(min_length=2, max_length=80)
    password: str = Field(min_length=8, max_length=128)
    target_level: str = Field(default="B2 / IELTS 6.5+", max_length=40)


class LoginRequest(BaseModel):
    username: str = Field(min_length=2, max_length=40)
    password: str = Field(min_length=4, max_length=128)


class TwoFactorLoginRequest(BaseModel):
    challenge_token: str = Field(min_length=20)
    code: str = Field(min_length=6, max_length=16)


class RefreshTokenRequest(BaseModel):
    refresh_token: str = Field(min_length=20)


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(min_length=4, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


class TwoFactorVerifySetupRequest(BaseModel):
    code: str = Field(min_length=6, max_length=8)


class TwoFactorDisableRequest(BaseModel):
    password: str = Field(min_length=4, max_length=128)
    code: str = Field(min_length=6, max_length=16)


class TelegramOtpRequest(BaseModel):
    telegram_handle: str = Field(min_length=2, max_length=50)
    full_name: str = Field(default="Telegram Student", min_length=2, max_length=80)


class TelegramOtpVerifyRequest(BaseModel):
    telegram_handle: str = Field(min_length=2, max_length=50)
    code: str = Field(min_length=4, max_length=12)


class TelegramMagicLoginRequest(BaseModel):
    token: str = Field(min_length=16, max_length=128)


class TelegramWebAppLoginRequest(BaseModel):
    init_data: str = Field(min_length=10, max_length=4096)


class UnitQuizSubmitRequest(BaseModel):
    answers: dict[int, int]


class WordMasteryRequest(BaseModel):
    word_id: int
    status: str = Field(pattern="^(learning|mastered)$")


class MockSubmitRequest(BaseModel):
    answers: dict[int, int]
    duration_seconds: int = Field(default=0, ge=0)


class CourseCreateRequest(BaseModel):
    slug: str = Field(min_length=2, max_length=60)
    title_uz: str = Field(min_length=2, max_length=120)
    title_en: str = Field(min_length=2, max_length=120)
    subtitle_uz: str = Field(min_length=2, max_length=240)
    subtitle_en: str = Field(min_length=2, max_length=240)
    level: str = Field(default="B2", max_length=20)
    badge: str = Field(default="YANGI", max_length=20)
    accent_color: str = Field(default="blue", max_length=20)


class UnitCreateRequest(BaseModel):
    course_id: int
    unit_number: int = Field(ge=1)
    title_uz: str = Field(min_length=2, max_length=120)
    title_en: str = Field(min_length=2, max_length=120)
    summary_uz: str = Field(min_length=2, max_length=240)
    summary_en: str = Field(min_length=2, max_length=240)
    grammar_title: str = Field(min_length=2, max_length=140)
    grammar_markdown: str = Field(min_length=5)
    common_mistake_uz: str = Field(min_length=2)


class VocabularyCreateRequest(BaseModel):
    unit_id: int
    word: str = Field(min_length=1, max_length=80)
    ipa: str = Field(default="", max_length=80)
    part_of_speech: str = Field(default="noun", max_length=30)
    translation_uz: str = Field(min_length=1, max_length=160)
    definition_en: str = Field(min_length=2, max_length=240)
    example_en: str = Field(min_length=2, max_length=260)
    example_uz: str = Field(min_length=2, max_length=260)


class QuestionCreateRequest(BaseModel):
    unit_id: int | None = None
    mock_id: int | None = None
    passage_title: str = ""
    passage_text: str = ""
    prompt: str = Field(min_length=3)
    options: list[str] = Field(min_length=2, max_length=6)
    correct_index: int = Field(ge=0, le=5)
    explanation_uz: str = Field(min_length=2)
    explanation_en: str = Field(min_length=2)
    topic_tag: str = Field(default="Grammar", max_length=40)
