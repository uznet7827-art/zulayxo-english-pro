"""Seeds Zulayho ustoz's 300 Grammar & Vocabulary topics (A1-C1, 100 Qs each = 30,000).

Structure aligned cleanly with Zulayho ustoz's 5-level syllabus:
- 5 CEFR levels (A1, A2, B1, B2, C1) — zero legacy "Asosiy" clutter
- 60 topics per level: Grammar G1..G30 (unit_number 101..130) & Vocabulary V1..V30 (201..230)
- 100 unique questions per topic (300 x 100 = 30,000 total questions)
- First 3 lessons per level (G1, G2, V1 -> 15 free units = 1,500 questions) open free to all users.
"""
from __future__ import annotations

import json
import re
from typing import Any

from .pro_pack import build_question
from .zulayho_grammar_data_a1 import A1_GRAMMAR_BANKS
from .zulayho_grammar_data_a2 import A2_GRAMMAR_BANKS
from .zulayho_grammar_data_b1 import B1_GRAMMAR_BANKS
from .zulayho_grammar_data_b2 import B2_GRAMMAR_BANKS
from .zulayho_grammar_data_c1 import C1_GRAMMAR_BANKS
from .zulayho_grammar_engine import expand_grammar_topic, expand_vocab_topic
from .zulayho_topics_a1 import A1_TOPICS
from .zulayho_topics_a2 import A2_TOPICS
from .zulayho_topics_b1 import B1_TOPICS
from .zulayho_topics_b2 import B2_TOPICS
from .zulayho_topics_c1 import C1_TOPICS
from .zulayho_vocab_lexemes_a1 import A1_VOCAB_BANKS
from .zulayho_vocab_lexemes_a2 import A2_VOCAB_BANKS
from .zulayho_vocab_lexemes_b1 import B1_VOCAB_BANKS
from .zulayho_vocab_lexemes_b2 import B2_VOCAB_BANKS
from .zulayho_vocab_lexemes_c1 import C1_VOCAB_BANKS

PACK_300_KEY = "pack:zulayho_100q_v3"
QUESTIONS_PER_TOPIC = 100
FREE_TOPICS_PER_LEVEL = {("grammar", 1), ("grammar", 2), ("vocabulary", 1)}

LEVEL_METADATA: list[tuple[str, str, str, int]] = [
    ("elementary-a1", "🌱 Elementary (A1)", "Boshlang'ich asos: 30 ta Grammar + 30 ta Vocabulary dars (har birida 100 ta test)", 1),
    ("pre-intermediate-a2", "📘 Pre-Intermediate (A2)", "Kundalik muloqot: 30 ta Grammar + 30 ta Vocabulary dars (har birida 100 ta test)", 2),
    ("intermediate-b1", "📗 Intermediate (B1)", "Mustaqil daraja: 30 ta Grammar + 30 ta Vocabulary dars (har birida 100 ta test)", 3),
    ("upper-intermediate-b2", "📙 Upper-Intermediate (B2)", "Yuqori bosqich: 30 ta Grammar + 30 ta Vocabulary dars (har birida 100 ta test)", 4),
    ("advanced-c1", "🎓 Advanced (C1)", "Akademik va IELTS C1: 30 ta Grammar + 30 ta Vocabulary dars (har birida 100 ta test)", 5),
]

LEVEL_TOPICS_BY_SLUG: dict[str, list[dict[str, Any]]] = {
    "elementary-a1": A1_TOPICS,
    "pre-intermediate-a2": A2_TOPICS,
    "intermediate-b1": B1_TOPICS,
    "upper-intermediate-b2": B2_TOPICS,
    "advanced-c1": C1_TOPICS,
}

_GRAMMAR_BANKS_BY_SLUG: dict[str, dict[int, list[tuple]]] = {
    "elementary-a1": A1_GRAMMAR_BANKS,
    "pre-intermediate-a2": A2_GRAMMAR_BANKS,
    "intermediate-b1": B1_GRAMMAR_BANKS,
    "upper-intermediate-b2": B2_GRAMMAR_BANKS,
    "advanced-c1": C1_GRAMMAR_BANKS,
}

_VOCAB_BANKS_BY_SLUG: dict[str, dict[int, list[tuple[str, str, str, str]]]] = {
    "elementary-a1": A1_VOCAB_BANKS,
    "pre-intermediate-a2": A2_VOCAB_BANKS,
    "intermediate-b1": B1_VOCAB_BANKS,
    "upper-intermediate-b2": B2_VOCAB_BANKS,
    "advanced-c1": C1_VOCAB_BANKS,
}


def unit_number_for_topic(track: str, num: int) -> int:
    """Grammar topics -> 101..130; Vocabulary topics -> 201..230."""
    base = 100 if track == "grammar" else 200
    return base + int(num)


def _normalize_topic_name(text: str) -> str:
    cleaned = re.sub(r"^[^\w]*?(?:G\d+|V\d+|Unit\s*\d+)\s*[·.:-]*\s*", "", text.strip(), flags=re.I)
    cleaned = re.sub(r"^\d+[\.\)\-:\s]+", "", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip().lower()


def expanded_level_topics() -> dict[str, list[dict[str, Any]]]:
    """Return all 5 levels x 60 topics expanded to 100 unique questions per topic."""
    out: dict[str, list[dict[str, Any]]] = {}
    for slug, topics in LEVEL_TOPICS_BY_SLUG.items():
        g_banks = _GRAMMAR_BANKS_BY_SLUG[slug]
        v_banks = _VOCAB_BANKS_BY_SLUG[slug]
        level_items: list[dict[str, Any]] = []
        for item in topics:
            track = item["track"]
            num = int(item["num"])
            anchors = list(item["questions"])
            if track == "grammar":
                expanded_qs = expand_grammar_topic(
                    item["title"],
                    anchors,
                    g_banks.get(num, []),
                    target_count=QUESTIONS_PER_TOPIC,
                )
            else:
                expanded_qs = expand_vocab_topic(
                    item["title"],
                    anchors,
                    v_banks.get(num, []),
                    target_count=QUESTIONS_PER_TOPIC,
                )
            level_items.append(
                {
                    **item,
                    "unit_number": unit_number_for_topic(track, num),
                    "is_free": 1 if (track, num) in FREE_TOPICS_PER_LEVEL else 0,
                    "questions": expanded_qs,
                }
            )
        out[slug] = level_items
    return out


def find_curated_topic_content(title: str, level_slug: str | None = None) -> dict[str, Any] | None:
    """Match an uploaded topic title against Zulayho's curated 300-topic library."""
    needle = _normalize_topic_name(title)
    if not needle:
        return None
    slugs = [level_slug] if level_slug in LEVEL_TOPICS_BY_SLUG else list(LEVEL_TOPICS_BY_SLUG.keys())
    for slug in slugs:
        for item in LEVEL_TOPICS_BY_SLUG[slug]:
            if _normalize_topic_name(item["title"]) == needle:
                return item
    return None


def seed_zulayho_topics_pack(conn) -> int:
    """Insert all 300 Grammar & Vocabulary topics (100 Qs each = 30,000) using batched inserts."""
    if conn.execute("SELECT 1 FROM bot_meta WHERE key = ?", (PACK_300_KEY,)).fetchone():
        return 0

    question_rows: list[tuple[int, str, str, int, str]] = []
    for slug, topics in expanded_level_topics().items():
        cat = conn.execute("SELECT id FROM bot_categories WHERE slug = ?", (slug,)).fetchone()
        if not cat:
            continue
        cat_id = int(cat["id"])

        for item in topics:
            unit_number = int(item["unit_number"])
            existing = conn.execute(
                "SELECT id FROM bot_units WHERE category_id = ? AND (title = ? OR unit_number = ?)",
                (cat_id, item["title"], unit_number),
            ).fetchone()
            if existing:
                continue

            unit_id = conn.execute(
                "INSERT INTO bot_units (category_id, unit_number, title, is_free, rule_uz) VALUES (?, ?, ?, ?, ?)",
                (cat_id, unit_number, item["title"], int(item["is_free"]), item["rule_uz"]),
            ).lastrowid

            for raw_q in item["questions"]:
                prompt, options, correct_index, explanation = build_question(raw_q)
                question_rows.append(
                    (
                        int(unit_id),
                        prompt,
                        json.dumps(options, ensure_ascii=False),
                        int(correct_index),
                        explanation,
                    )
                )

    if question_rows:
        conn.executemany(
            "INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation) VALUES (?, ?, ?, ?, ?)",
            question_rows,
        )

    added_questions = len(question_rows)
    conn.execute("INSERT OR REPLACE INTO bot_meta (key, val) VALUES (?, ?)", (PACK_300_KEY, str(added_questions)))
    return added_questions
