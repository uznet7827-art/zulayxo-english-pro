"""Adds the Pro question pack and sets the free tier to 50 questions.

Both steps run once (recorded in bot_meta) and only ever add or relock units;
they never delete or rewrite questions, so edits made in the Admin Studio stay.
"""
from __future__ import annotations

import json
import random
from typing import Any

from .pro_bank_a1_a2 import PRO_UNITS_A1_A2
from .pro_bank_b1_b2 import PRO_UNITS_B1_B2
from .pro_bank_c1_listening import PRO_UNITS_C1_LISTENING

PACK_KEY = "pack:pro_v1"
FREE_TIER_KEY = "pack:free50_v1"
FREE_QUESTION_TARGET = 50

# Units that become Pro so the free units hold exactly 50 questions
# (they were free in the original 60-question free tier).
RELOCK_FOR_FREE_50 = (
    ("advanced-c1", 2, "Unit 2 · Native Idioms & Phrasal Verbs"),
    ("listening-lab", 2, "Unit 2 · Workplace & Travel Listening"),
)


def pro_units() -> dict[str, list[dict[str, Any]]]:
    merged: dict[str, list[dict[str, Any]]] = {}
    for part in (PRO_UNITS_A1_A2, PRO_UNITS_B1_B2, PRO_UNITS_C1_LISTENING):
        for slug, units in part.items():
            merged.setdefault(slug, []).extend(units)
    return merged


def build_question(raw: tuple) -> tuple[str, list[str], int, str]:
    """(prompt, correct, wrong[], explanation) -> (prompt, options, correct_index, explanation).

    Options are shuffled with a seed taken from the prompt, so the order is
    stable between restarts but the right answer is not always first.
    """
    prompt, correct, wrong, explanation = raw
    options = [correct, *wrong]
    random.Random(prompt).shuffle(options)
    return prompt, options, options.index(correct), explanation


def all_pro_questions() -> list[tuple[str, list[str], int, str]]:
    return [build_question(q) for units in pro_units().values() for u in units for q in u["questions"]]


def seed_pro_pack(conn) -> int:
    """Insert the Pro units once. Returns the number of questions added."""
    if conn.execute("SELECT 1 FROM bot_meta WHERE key = ?", (PACK_KEY,)).fetchone():
        return 0
    added = 0
    for slug, units in pro_units().items():
        cat = conn.execute("SELECT id FROM bot_categories WHERE slug = ?", (slug,)).fetchone()
        if not cat:
            continue  # the admin removed this section; don't bring it back
        for unit in units:
            exists = conn.execute(
                "SELECT 1 FROM bot_units WHERE category_id = ? AND title = ?", (cat["id"], unit["title"])
            ).fetchone()
            if exists:
                continue
            unit_id = conn.execute(
                "INSERT INTO bot_units (category_id, unit_number, title, is_free, rule_uz) VALUES (?, ?, ?, 0, ?)",
                (cat["id"], unit["unit_number"], unit["title"], unit["rule_uz"]),
            ).lastrowid
            for raw in unit["questions"]:
                prompt, options, correct_index, explanation = build_question(raw)
                conn.execute(
                    "INSERT INTO bot_questions (unit_id, prompt, options_json, correct_index, explanation) VALUES (?, ?, ?, ?, ?)",
                    (unit_id, prompt, json.dumps(options, ensure_ascii=False), correct_index, explanation),
                )
                added += 1
    conn.execute("INSERT OR REPLACE INTO bot_meta (key, val) VALUES (?, ?)", (PACK_KEY, str(added)))
    return added


def apply_free_tier(conn) -> None:
    """Once: make two of the original free units Pro, leaving 50 free questions."""
    if conn.execute("SELECT 1 FROM bot_meta WHERE key = ?", (FREE_TIER_KEY,)).fetchone():
        return
    for slug, number, title in RELOCK_FOR_FREE_50:
        conn.execute(
            """
            UPDATE bot_units SET is_free = 0
            WHERE unit_number = ? AND title = ?
              AND category_id = (SELECT id FROM bot_categories WHERE slug = ?)
            """,
            (number, title, slug),
        )
    conn.execute("INSERT OR REPLACE INTO bot_meta (key, val) VALUES (?, '1')", (FREE_TIER_KEY,))


def count_free_questions(conn) -> int:
    return conn.execute(
        "SELECT COUNT(*) FROM bot_questions q JOIN bot_units u ON u.id = q.unit_id WHERE u.is_free = 1"
    ).fetchone()[0]


MENU_V2_KEY = "pack:menu_v2"


def reset_menu_labels(conn) -> None:
    """Once: drop old admin overrides of the menu labels and the VIP text, so the
    new short, tidy menu and the price message show for everyone."""
    if conn.execute("SELECT 1 FROM bot_meta WHERE key = ?", (MENU_V2_KEY,)).fetchone():
        return
    conn.execute(
        "DELETE FROM bot_meta WHERE key LIKE 'txt:btn_%' OR key LIKE 'txt:wbtn_%' "
        "OR key IN ('txt:menu_placeholder', 'txt:subscribe_info')"
    )
    conn.execute("INSERT INTO bot_meta (key, val) VALUES (?, '1')", (MENU_V2_KEY,))
