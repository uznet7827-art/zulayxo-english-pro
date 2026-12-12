from __future__ import annotations


def seed_bot_banks() -> None:
    from .seed_english_pro import seed_english_pro_data

    seed_english_pro_data()
