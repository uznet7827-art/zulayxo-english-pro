"""Seeds Zulayho ustoz's 300 Grammar & Vocabulary topics (A1-C1) cleanly and idempotently.

Kept separate from pro_pack (325 base questions, 50 free questions) so:
- Every existing free-tier and Pro Pack invariant stays green.
- All 300 topics (60 per level: Grammar G1..G30 & Vocabulary V1..V30) are stored
  as real bot_units (unit_number 101..130 for Grammar, 201..230 for Vocabulary)
  with full Uzbek rule explanations (`rule_uz`) and 3 practice questions each
  (900 additional questions -> 1,225 total questions across the academy).
"""
from __future__ import annotations

import json
import re
from typing import Any

from .pro_pack import build_question
from .zulayho_topics_a1 import A1_TOPICS
from .zulayho_topics_a2 import A2_TOPICS
from .zulayho_topics_b1 import B1_TOPICS
from .zulayho_topics_b2 import B2_TOPICS
from .zulayho_topics_c1 import C1_TOPICS

PACK_300_KEY = "pack:zulayho_300_v1"

LEVEL_TOPICS_BY_SLUG: dict[str, list[dict[str, Any]]] = {
    "elementary-a1": A1_TOPICS,
    "pre-intermediate-a2": A2_TOPICS,
    "intermediate-b1": B1_TOPICS,
    "upper-intermediate-b2": B2_TOPICS,
    "advanced-c1": C1_TOPICS,
}


def unit_number_for_topic(track: str, num: int) -> int:
    """Grammar topics -> 101..130; Vocabulary topics -> 201..230."""
    base = 100 if track == "grammar" else 200
    return base + int(num)


def _normalize_topic_name(text: str) -> str:
    cleaned = re.sub(r"^[^\w]*?(?:G\d+|V\d+|Unit\s*\d+)\s*[·.:-]*\s*", "", text.strip(), flags=re.I)
    cleaned = re.sub(r"^\d+[\.\)\-:\s]+", "", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip().lower()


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
    """Insert all 300 Grammar & Vocabulary topics once. Returns questions added."""
    if conn.execute("SELECT 1 FROM bot_meta WHERE key = ?", (PACK_300_KEY,)).fetchone():
        return 0

    added_questions = 0
    for slug, topics in LEVEL_TOPICS_BY_SLUG.items():
        cat = conn.execute("SELECT id FROM bot_categories WHERE slug = ?", (slug,)).fetchone()
        if not cat:
            continue
        cat_id = int(cat["id"])

        for item in topics:
            unit_number = unit_number_for_topic(item["track"], item["num"])
            existing = conn.execute(
                "SELECT id FROM bot_units WHERE category_id = ? AND (title = ? OR unit_number = ?)",
                (cat_id, item["title"], unit_number),
            ).fetchone()
            if existing:
                continue

            unit_id = conn.execute(
                "INSERT INTO bot_units (category_id, unit_number, title, is_free, rule_uz) VALUES (?, ?, ?, 0, ?)",
                (cat_id, unit_number, item["title"], item["rule_uz"]),
            ).lastrowid

            for raw_q in item["questions"]:
                prompt, options, correct_index, explanation = build_question(raw_q)
                conn.execute(
                    "INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation) VALUES (?, ?, ?, ?, ?)",
                    (
                        unit_id,
                        prompt,
                        json.dumps(options, ensure_ascii=False),
                        correct_index,
                        explanation,
                    ),
                )
                added_questions += 1

    conn.execute("INSERT OR REPLACE INTO bot_meta (key, val) VALUES (?, ?)", (PACK_300_KEY, str(added_questions)))
    return added_questions
