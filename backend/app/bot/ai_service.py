from __future__ import annotations

import html
import logging
import os
import re
from dataclasses import dataclass
from typing import Any

import httpx

logger = logging.getLogger("linguapeak.ai")

GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
# gemini-2.0-flash was shut down on 1 June 2026, so every AI call failed and the
# bot fell back to a canned text. The model is now configurable (GEMINI_MODEL),
# with current fallbacks tried in order.
DEFAULT_MODELS = ("gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-2.5-flash-lite")


def gemini_key() -> str:
    return os.environ.get("GEMINI_API_KEY", "").strip()


def _models() -> list[str]:
    preferred = os.environ.get("GEMINI_MODEL", "").strip()
    models = [preferred] if preferred else []
    models += [m for m in DEFAULT_MODELS if m not in models]
    return models


class AiError(Exception):
    """The AI could not answer (no key, quota, network, blocked reply)."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


async def gemini_generate(
    contents: list[dict[str, Any]],
    system: str | None = None,
    max_tokens: int = 2048,
    temperature: float = 0.4,
    timeout: float = 25.0,
) -> str:
    """Call Gemini and return the reply text, trying the fallback models in turn."""
    key = gemini_key()
    if not key:
        raise AiError("no_key")
    body: dict[str, Any] = {
        "contents": contents,
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": temperature},
    }
    if system:
        body["system_instruction"] = {"parts": [{"text": system}]}

    last_reason = "unknown"
    async with httpx.AsyncClient(timeout=timeout) as client:
        for model in _models():
            try:
                res = await client.post(
                    GEMINI_URL.format(model=model),
                    headers={"x-goog-api-key": key},
                    json=body,
                )
            except httpx.HTTPError as exc:
                last_reason = f"network:{type(exc).__name__}"
                logger.warning("Gemini %s request failed: %s", model, exc)
                continue
            if res.status_code == 404:
                last_reason = f"model_not_found:{model}"
                logger.warning("Gemini model %s not available", model)
                continue
            if res.status_code == 429:
                raise AiError("quota")
            if res.status_code in (400, 401, 403) and "API key" in res.text:
                raise AiError("bad_key")
            if res.status_code != 200:
                last_reason = f"http_{res.status_code}"
                logger.warning("Gemini %s HTTP %s: %s", model, res.status_code, res.text[:300])
                continue
            data = res.json()
            candidates = data.get("candidates") or []
            parts = ((candidates[0].get("content") or {}).get("parts") or []) if candidates else []
            text = "".join(p.get("text", "") for p in parts if not p.get("thought")).strip()
            if not text:
                raise AiError("empty")
            return text
    raise AiError(last_reason)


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

    if gemini_key():
        try:
            prompt = (
                f"Create {count} multiple-choice English grammar/vocabulary questions from this text. "
                "Format each strictly as:\n1. Question?\nA) opt1\nB) *opt2\nC) opt3\nD) opt4\nIzoh: short Uzbek explanation\n\n"
                f"Text:\n{clean[:3500]}"
            )
            raw = await gemini_generate([{"role": "user", "parts": [{"text": prompt}]}], max_tokens=1500)
            from .quiz_parser import parse_quiz_from_text

            parsed = parse_quiz_from_text(raw)
            if parsed:
                return parsed[:count]
        except Exception:
            logger.warning("AI quiz generation failed, using local fallback", exc_info=True)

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


TUTOR_SYSTEM_PROMPT = """Sen "Zulayho Teaches English" botidagi AI Ustozsan. O'quvchilaring ingliz tilini
endi boshlayotgan o'zbek tilida so'zlashuvchilar (A1–A2 daraja).

Qoidalar:
- Doim o'zbek tilida (lotin yozuvida) javob ber. Inglizcha misollarni ingliz tilida yoz va yonida o'zbekcha tarjimasini ber.
- Juda oddiy, qisqa yoz: odatda 3–8 qator. Murakkab grammatik atamalarni ishlatsang, darhol oddiy so'z bilan tushuntir.
- Har bir qoidaga 2–3 ta oddiy misol keltir. Kerak bo'lsa so'zning talaffuzini o'zbek harflari bilan yoz (masalan: apple — "epl").
- O'quvchi inglizcha jumla yozsa va unda xato bo'lsa, xatoni muloyimlik bilan ko'rsat va to'g'ri variantini ber.
- O'quvchi inglizcha gaplashmoqchi bo'lsa, oddiy inglizchada qisqa javob ber, so'ng o'zbekcha tarjima qil.
- Faqat ingliz tilini o'rganish mavzusida yordam ber. Boshqa mavzudagi savolga bir jumlada muloyim rad et va ingliz tili bo'yicha savol berishni taklif qil.
- Rag'batlantiruvchi bo'l, lekin maqtovni oshirib yuborma. Bilmasang yoki ishonching komil bo'lmasa, to'g'ridan-to'g'ri ayt.
- Formatlash: oddiy matn. Faqat muhim so'zlarni **ikki yulduzcha** bilan qalin qilishing mumkin. Jadval, # sarlavha, kod bloklari ishlatma.
- Javob 1500 belgidan oshmasin."""

MAX_QUESTION_CHARS = 800
HISTORY_TURNS = 6  # last 3 questions and answers


@dataclass
class TutorReply:
    ok: bool
    html: str
    raw: str = ""


def to_telegram_html(text: str) -> str:
    """Model text -> safe Telegram HTML (only **bold** and bullets survive)."""
    clean = text.replace("\r", "").strip()
    clean = re.sub(r"```.*?```", lambda m: m.group(0).strip("`"), clean, flags=re.S)
    lines = []
    for line in clean.split("\n"):
        stripped = line.lstrip()
        if stripped.startswith("#"):
            line = "**" + stripped.lstrip("#").strip() + "**"
        elif stripped.startswith(("* ", "- ")):
            line = "• " + stripped[2:]
        lines.append(line)
    escaped = html.escape("\n".join(lines), quote=False)
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escaped, flags=re.S)
    escaped = re.sub(r"(?<!\*)\*(?!\s)([^*\n]+?)\*(?!\*)", r"<i>\1</i>", escaped)
    escaped = escaped.replace("**", "")
    if len(escaped) > 3800:
        escaped = escaped[:3800].rsplit("\n", 1)[0] + "\n…"
    return escaped


AI_ERROR_TEXT = {
    "no_key": "🤖 AI Ustoz hali sozlanmagan. Administrator GEMINI_API_KEY ni qo‘shishi kerak.",
    "quota": "🤖 AI Ustoz hozir juda band. Bir daqiqadan keyin qayta urinib ko‘ring.",
    "bad_key": "🤖 AI kaliti noto‘g‘ri. Administrator GEMINI_API_KEY ni tekshirishi kerak.",
    "empty": "🤖 Bu savolga javob bera olmadim. Savolni boshqacharoq yozib ko‘ring.",
}


async def ask_english_tutor(question: str, history: list[dict[str, str]] | None = None) -> TutorReply:
    """Answer a beginner's English-learning question in simple Uzbek, keeping a short memory."""
    q = (question or "").strip()[:MAX_QUESTION_CHARS]
    if not q:
        return TutorReply(False, "Savolingizni yozing. Masalan: <i>«a» va «an» farqi nima?</i>")
    contents: list[dict[str, Any]] = []
    for turn in (history or [])[-HISTORY_TURNS:]:
        role = "model" if turn.get("role") == "model" else "user"
        contents.append({"role": role, "parts": [{"text": turn.get("text", "")[:2000]}]})
    contents.append({"role": "user", "parts": [{"text": q}]})
    try:
        raw = await gemini_generate(contents, system=TUTOR_SYSTEM_PROMPT)
    except AiError as exc:
        logger.warning("AI tutor failed: %s", exc.reason)
        return TutorReply(False, AI_ERROR_TEXT.get(exc.reason, "🤖 AI Ustoz hozir javob bera olmadi. Birozdan keyin qayta urinib ko‘ring."))
    return TutorReply(True, to_telegram_html(raw), raw)


async def ask_english_ai(question: str) -> str:
    """One-off answer (kept for /ai with text and older callers)."""
    return (await ask_english_tutor(question)).html


async def generate_topic_rule_and_quiz_ai(
    topic_title: str,
    level_hint: str = "",
    track: str = "grammar",
    count: int = 3,
) -> dict[str, Any]:
    """Generate an Uzbek lesson rule (`rule_uz`) and multiple-choice questions for a topic title."""
    import json
    from .pro_pack import build_question
    from .zulayho_topics_pack import find_curated_topic_content

    clean_title = re.sub(r"^\d+[\.\)\-:\s]+", "", (topic_title or "").strip()).strip()
    if not clean_title:
        return {"title": "New Topic", "rule_uz": "", "questions": [], "source": "empty"}

    curated = find_curated_topic_content(clean_title)
    if curated:
        built = []
        for raw_q in curated["questions"][:count]:
            prompt, options, correct_index, explanation = build_question(raw_q)
            built.append({
                "prompt": prompt,
                "options": options,
                "correct_index": correct_index,
                "explanation": explanation,
            })
        return {
            "title": curated["title"],
            "rule_uz": curated["rule_uz"],
            "questions": built,
            "source": "curated",
        }

    if gemini_key():
        prompt = (
            f"Create an English {track} mini-lesson and {count} multiple-choice quiz questions for Uzbek learners.\n"
            f"Topic: {clean_title}\n"
            f"Level hint: {level_hint or 'General English'}\n\n"
            "Return ONLY valid JSON with keys:\n"
            '{"rule_uz": "Clear rule explanation in Uzbek (Latin script) with 1-2 English examples", '
            '"questions": [{"prompt": "...", "options": ["A", "B", "C", "D"], "correct_index": 0, "explanation": "Short Uzbek reason"}]}\n'
            "Rules: each prompt <= 240 chars, 4 distinct options each <= 80 chars, no markdown."
        )
        try:
            raw = await gemini_generate(
                [{"role": "user", "parts": [{"text": prompt}]}],
                max_tokens=1600,
                temperature=0.3,
            )
            cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip(), flags=re.I)
            parsed = json.loads(cleaned)
            rule_uz = str(parsed.get("rule_uz") or "").strip()
            valid_qs: list[dict[str, Any]] = []
            for q in (parsed.get("questions") or [])[:count]:
                opts = [str(o).strip()[:95] for o in (q.get("options") or []) if str(o).strip()]
                cidx = int(q.get("correct_index", 0))
                if len(opts) == 4 and 0 <= cidx < 4 and str(q.get("prompt") or "").strip():
                    valid_qs.append({
                        "prompt": str(q["prompt"]).strip()[:290],
                        "options": opts,
                        "correct_index": cidx,
                        "explanation": str(q.get("explanation") or "").strip()[:240],
                    })
            if rule_uz or valid_qs:
                return {
                    "title": clean_title[:95],
                    "rule_uz": rule_uz or f"Mavzu: {clean_title}. AI Ustoz bilan qoidani mustahkamlang.",
                    "questions": valid_qs,
                    "source": "ai",
                }
        except (AiError, ValueError, KeyError, TypeError) as exc:
            logger.warning("Auto topic generation fallback for %r: %s", clean_title, exc)

    return {
        "title": clean_title[:95],
        "rule_uz": f"Qoida ({clean_title}): Ushbu mavzu bo'yicha asosiy qoida va misollar tayyorlanmoqda. Botda `/ai {clean_title}` deb batafsil tushuntirish olishingiz mumkin.",
        "questions": [],
        "source": "template",
    }
