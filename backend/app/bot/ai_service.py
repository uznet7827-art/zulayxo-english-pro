from __future__ import annotations

import os
import re
from typing import Any

import httpx


async def generate_quiz_from_plain_text_ai(
    text: str,
    count: int = 5,
) -> list[dict[str, Any]]:
    """
    Generate multiple-choice English questions from raw PDF/article text.
    Uses GEMINI_API_KEY or OPENAI_API_KEY if configured, with a fast local cloze fallback.
    """
    clean = re.sub(r"\s+", " ", text).strip()
    if len(clean) < 30:
        return []

    gemini_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if gemini_key:
        try:
            prompt = (
                f"Create {count} multiple-choice English grammar/vocabulary questions from this text. "
                "Format each strictly as:\n1. Question?\nA) opt1\nB) *opt2\nC) opt3\nD) opt4\nIzoh: short Uzbek explanation\n\n"
                f"Text:\n{clean[:3500]}"
            )
            async with httpx.AsyncClient(timeout=15.0) as client:
                res = await client.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={gemini_key}",
                    json={"contents": [{"parts": [{"text": prompt}]}]},
                )
                if res.status_code == 200:
                    raw = res.json()["candidates"][0]["content"]["parts"][0]["text"]
                    from .quiz_parser import parse_quiz_from_text

                    parsed = parse_quiz_from_text(raw)
                    if parsed:
                        return parsed[:count]
        except Exception:
            pass

    # Fast local fallback: build smart fill-in-the-blank questions from key sentences
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", clean) if 35 <= len(s.strip()) <= 200]
    distractor_pool = ["although", "however", "because", "through", "between", "important", "different", "usually"]
    questions: list[dict[str, Any]] = []
    for sent in sentences[: count * 2]:
        words = re.findall(r"\b[A-Za-z]{5,12}\b", sent)
        if not words:
            continue
        target = max(words, key=len)
        blanked = re.sub(rf"\b{re.escape(target)}\b", "___", sent, count=1)
        if blanked == sent:
            continue
        opts = [target] + [w for w in distractor_pool if w.lower() != target.lower()][:3]
        questions.append(
            {
                "prompt": blanked[:295],
                "options": opts[:4],
                "correct_index": 0,
                "explanation": f"Matn bo'yicha to'g'ri so'z: '{target}'.",
            }
        )
        if len(questions) >= count:
            break
    return questions


async def ask_english_ai(question: str) -> str:
    """Answer an English grammar/vocabulary question in Uzbek."""
    q = question.strip()
    if not q:
        return "Savolingizni yozing, masalan: /ai Present Perfect va Past Simple farqi nima?"

    gemini_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if gemini_key:
        try:
            async with httpx.AsyncClient(timeout=12.0) as client:
                res = await client.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={gemini_key}",
                    json={
                        "contents": [
                            {
                                "parts": [
                                    {
                                        "text": (
                                            "Sen Zulayho Teaches English platformasining AI ustozisan. "
                                            "Savolga o'zbek tilida qisqa, aniq va misollar bilan javob ber:\n" + q
                                        )
                                    }
                                ]
                            }
                        ]
                    },
                )
                if res.status_code == 200:
                    return res.json()["candidates"][0]["content"]["parts"][0]["text"][:3500]
        except Exception:
            pass

    return (
        "🤖 <b>Zulayho AI Yordamchi</b>\n\n"
        f"Savolingiz: <i>{q}</i>\n\n"
        "• Grammatika qoidalari va misollar uchun Mini App’dagi <b>Mavzu Qoidasi</b> bo‘limini oching.\n"
        "• So‘z tarjimasi va talaffuzi uchun <code>/word soz</code> buyrug‘idan foydalaning."
    )
