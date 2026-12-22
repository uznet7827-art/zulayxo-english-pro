from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Iterable

from fpdf import FPDF

from ..config import BASE_DIR
from ..database import db_session

TMP_PDF_DIR = BASE_DIR / "tmp_files" / "pdfs"


def _ensure_dir() -> Path:
    TMP_PDF_DIR.mkdir(parents=True, exist_ok=True)
    return TMP_PDF_DIR


def _register_unicode_fonts(pdf: FPDF) -> str:
    candidates = [
        ("C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/segoeuib.ttf"),
        ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
    ]
    for reg, bold in candidates:
        if os.path.exists(reg):
            pdf.add_font("UI", "", reg)
            if os.path.exists(bold):
                pdf.add_font("UI", "B", bold)
            else:
                pdf.add_font("UI", "B", reg)
            return "UI"
    return "Helvetica"


def _write_block(pdf: FPDF, h: float, text: str) -> None:
    pdf.set_x(pdf.l_margin)
    if pdf.font_family == "Helvetica":
        text = (
            text.replace("‘", "'")
            .replace("’", "'")
            .replace("“", '"')
            .replace("”", '"')
            .replace("—", "-")
            .replace("·", "-")
            .encode("latin-1", "replace")
            .decode("latin-1")
        )
    pdf.multi_cell(pdf.epw, h, text, new_x="LMARGIN", new_y="NEXT")


def _new_pdf(title: str, subtitle: str) -> tuple[FPDF, str]:
    pdf = FPDF(format="A4")
    pdf.set_margins(15, 15, 15)
    pdf.set_auto_page_break(auto=True, margin=15)
    font = _register_unicode_fonts(pdf)
    pdf.add_page()

    pdf.set_font(font, "B", 16)
    pdf.set_text_color(18, 28, 45)
    _write_block(pdf, 8.5, title)

    pdf.set_font(font, "", 10)
    pdf.set_text_color(90, 105, 130)
    _write_block(pdf, 5.5, subtitle)
    pdf.ln(3)
    pdf.set_draw_color(200, 210, 225)
    pdf.line(pdf.l_margin, pdf.get_y(), pdf.w - pdf.r_margin, pdf.get_y())
    pdf.ln(5)
    return pdf, font


def generate_study_pdf(kind: str) -> Path:
    out_dir = _ensure_dir()
    if kind == "idioms_cards":
        return _build_idioms_cards_pdf(out_dir / "ZulayxoPro_Idioms_Nuances.pdf")
    if kind == "vocab":
        return _build_vocab_pdf(out_dir / "ZulayxoPro_IELTS_Lugat.pdf")
    if kind == "collocations":
        return _build_collocations_pdf(out_dir / "ZulayxoPro_Collocations_Transformations.pdf")
    return _build_grammar_pdf(out_dir / "ZulayxoPro_CEFR_Grammar_Guide.pdf")


def _build_idioms_cards_pdf(out_path: Path) -> Path:
    with db_session() as conn:
        rows = conn.execute(
            "SELECT kind, term_en, short_uz, explanation_uz, example_text FROM english_cards ORDER BY kind ASC, id ASC"
        ).fetchall()

    pdf, font = _new_pdf(
        "Zulayxo English Pro — Native Idioms, Phrasal Verbs & C1 Nuances",
        "British Council va Cambridge C1 manbalaridan saralangan iboralar, chalkash so'zlar va misollar",
    )

    labels = {
        "idiom": "Native Idioms",
        "nuance": "Confusable Words & C1 Nuances",
        "phrasal": "High-Value Phrasal Verbs",
    }
    cur_kind = ""
    for idx, r in enumerate(rows, 1):
        if r["kind"] != cur_kind:
            cur_kind = r["kind"]
            pdf.ln(2)
            pdf.set_font(font, "B", 12)
            pdf.set_text_color(12, 118, 92)
            _write_block(pdf, 7, labels.get(cur_kind, cur_kind.title()))
            pdf.ln(1)

        pdf.set_font(font, "B", 10.5)
        pdf.set_text_color(20, 25, 35)
        _write_block(pdf, 5.5, f"{idx}. {r['term_en']} — {r['short_uz']}")

        pdf.set_font(font, "", 9.5)
        pdf.set_text_color(65, 75, 90)
        _write_block(pdf, 5, f"   Izoh: {r['explanation_uz']}")
        if r["example_text"]:
            _write_block(pdf, 5, f"   Misol: {r['example_text']}")
        pdf.ln(1.5)

    pdf.output(str(out_path))
    return out_path


def _build_vocab_pdf(out_path: Path) -> Path:
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT v.word, v.ipa, v.part_of_speech, v.translation_uz, v.definition_en, v.example_en,
                   u.title_uz AS unit_title
            FROM vocabulary v
            JOIN units u ON u.id = v.unit_id
            ORDER BY u.id ASC, v.id ASC
            """
        ).fetchall()

    pdf, font = _new_pdf(
        "Zulayxo English Pro — IELTS & CEFR Akademik Lug'at",
        "Saralangan akademik so'zlar, IPA transkripsiya, o'zbekcha tarjima va kontekstual misollar",
    )

    current_unit = ""
    for idx, row in enumerate(rows, 1):
        if row["unit_title"] != current_unit:
            current_unit = row["unit_title"]
            pdf.ln(2)
            pdf.set_font(font, "B", 12)
            pdf.set_text_color(15, 95, 165)
            _write_block(pdf, 7, f"Bo'lim: {current_unit}")
            pdf.ln(1)

        pdf.set_font(font, "B", 11)
        pdf.set_text_color(20, 25, 35)
        ipa = f"  [{row['ipa']}]" if row["ipa"] else ""
        _write_block(pdf, 6, f"{idx}. {row['word']}{ipa} ({row['part_of_speech']}) — {row['translation_uz']}")

        pdf.set_font(font, "", 9.5)
        pdf.set_text_color(70, 80, 95)
        _write_block(pdf, 5, f"   Ta'rif: {row['definition_en']}")
        _write_block(pdf, 5, f"   Misol: {row['example_en']}")
        pdf.ln(2)

    pdf.output(str(out_path))
    return out_path


def _build_collocations_pdf(out_path: Path) -> Path:
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT bq.prompt, bq.options_json, bq.correct_index, bq.explanation, bu.title AS unit_title
            FROM bot_questions bq
            JOIN bot_units bu ON bu.id = bq.unit_id
            JOIN bot_categories bc ON bc.id = bu.category_id
            WHERE bc.slug IN ('c1-context-cloze', 'key-word-transformations', 'confusable-words-nuances')
            ORDER BY bc.id ASC, bu.unit_number ASC, bq.id ASC
            """
        ).fetchall()

    pdf, font = _new_pdf(
        "Zulayxo English Pro — C1 Collocations, Transformations & Usage",
        "Cambridge CAE & IELTS imtihonlarida uchraydigan kollokatsiyalar va izohli kalitlar",
    )

    current_unit = ""
    for idx, row in enumerate(rows, 1):
        if row["unit_title"] != current_unit:
            current_unit = row["unit_title"]
            pdf.ln(2)
            pdf.set_font(font, "B", 12)
            pdf.set_text_color(12, 118, 92)
            _write_block(pdf, 7, current_unit)
            pdf.ln(1)

        opts = json.loads(row["options_json"])
        answer_text = opts[row["correct_index"]] if row["correct_index"] < len(opts) else ""

        pdf.set_font(font, "B", 10.5)
        pdf.set_text_color(20, 25, 35)
        _write_block(pdf, 5.5, f"{idx}. {row['prompt']}")

        pdf.set_font(font, "", 9.5)
        pdf.set_text_color(30, 120, 70)
        _write_block(pdf, 5, f"   To'g'ri javob: {answer_text}")
        if row["explanation"]:
            pdf.set_text_color(75, 85, 100)
            _write_block(pdf, 5, f"   Izoh: {row['explanation']}")
        pdf.ln(2)

    pdf.output(str(out_path))
    return out_path


def _build_grammar_pdf(out_path: Path) -> Path:
    with db_session() as conn:
        rows = conn.execute(
            """
            SELECT u.unit_number, u.title_uz, u.grammar_title, u.grammar_markdown, u.common_mistake_uz,
                   c.title_uz AS course_title
            FROM units u
            JOIN courses c ON c.id = u.course_id
            ORDER BY c.sort_order ASC, u.unit_number ASC
            """
        ).fetchall()

    pdf, font = _new_pdf(
        "Zulayxo English Pro — CEFR B2-C1 Grammatika & Strategiya Qo'llanmasi",
        "Asosiy grammatika qoidalari, namunalar va ko'p uchraydigan xatolar tahlili",
    )

    for idx, row in enumerate(rows, 1):
        pdf.set_font(font, "B", 12)
        pdf.set_text_color(30, 64, 175)
        _write_block(pdf, 7, f"{idx}. [{row['course_title']}] {row['title_uz']}")

        pdf.set_font(font, "B", 10)
        pdf.set_text_color(20, 25, 35)
        _write_block(pdf, 6, row["grammar_title"])

        clean_md = re.sub(r"[#*_`]+", "", row["grammar_markdown"]).strip()
        pdf.set_font(font, "", 9.5)
        pdf.set_text_color(60, 70, 85)
        _write_block(pdf, 5, clean_md)

        if row["common_mistake_uz"]:
            pdf.set_text_color(175, 45, 55)
            _write_block(pdf, 5, f"Diqqat (keng tarqalgan xato): {row['common_mistake_uz']}")
        pdf.ln(3)

    pdf.output(str(out_path))
    return out_path


def generate_quiz_sample_pdf(lines: Iterable[str]) -> Path:
    out_dir = _ensure_dir()
    out_path = out_dir / "ZulayxoPro_Quiz_Shablon.pdf"
    pdf, font = _new_pdf(
        "Zulayho Teaches English (@Zulayxo1eng_bot) — PDF Quiz Shablon",
        "Quyidagi ko'rinishdagi savollarni yuborsangiz, bot avtomatik Telegram Quiz ga aylantiradi",
    )
    pdf.set_font(font, "", 10.5)
    pdf.set_text_color(25, 30, 40)
    for line in lines:
        _write_block(pdf, 5.5, line if line.strip() else " ")
    pdf.output(str(out_path))
    return out_path


def _safe_pdf_text(font: str, text: str) -> str:
    clean = (text or "").strip()
    clean = re.sub(r"[\U00010000-\U0010FFFF]", "", clean).strip()
    clean = (
        clean.replace("‘", "'")
        .replace("’", "'")
        .replace("ʻ", "'")
        .replace("ʼ", "'")
        .replace("“", '"')
        .replace("”", '"')
        .replace("—", "-")
        .replace("·", "-")
    )
    if font == "Helvetica":
        return clean.encode("latin-1", "replace").decode("latin-1")
    return clean


def generate_topic_certificate_pdf(
    *,
    student_name: str,
    topic_title: str,
    score: int,
    total: int,
    tg_id: int = 0,
    cefr_label: str = "",
) -> Path:
    """Create a landscape A4 PDF completion certificate carrying the test's topic name."""
    import datetime
    import hashlib

    out_dir = _ensure_dir()
    safe_slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", (topic_title or "test")[:36]).strip("_") or "test"
    stamp = hashlib.md5(f"{tg_id}:{topic_title}:{score}:{total}".encode("utf-8")).hexdigest()[:8].upper()
    out_path = out_dir / f"Sertifikat_{safe_slug}_{stamp}.pdf"

    pdf = FPDF(orientation="L", format="A4")
    pdf.set_auto_page_break(auto=False)
    font = _register_unicode_fonts(pdf)
    pdf.add_page()

    w, h = pdf.w, pdf.h
    pdf.set_fill_color(252, 250, 244)
    pdf.rect(0, 0, w, h, style="F")

    pdf.set_draw_color(20, 42, 86)
    pdf.set_line_width(1.6)
    pdf.rect(10, 10, w - 20, h - 20)
    pdf.set_draw_color(217, 159, 38)
    pdf.set_line_width(0.8)
    pdf.rect(14, 14, w - 28, h - 28)

    pdf.set_fill_color(20, 42, 86)
    pdf.rect(14, 14, w - 28, 28, style="F")
    pdf.set_y(19)
    pdf.set_font(font, "B", 15)
    pdf.set_text_color(253, 224, 132)
    pdf.cell(0, 8, _safe_pdf_text(font, "ZULAYHO TEACHES ENGLISH ACADEMY"), align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font(font, "", 9.5)
    pdf.set_text_color(226, 232, 240)
    pdf.cell(0, 6, _safe_pdf_text(font, "A1 - C1 General English & IELTS Interactive Studio  |  @Zulayxo1eng_bot"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_y(52)
    pdf.set_font(font, "B", 28)
    pdf.set_text_color(20, 42, 86)
    pdf.cell(0, 12, "SERTIFIKAT", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font(font, "B", 10)
    pdf.set_text_color(180, 125, 22)
    pdf.cell(0, 6, "CERTIFICATE OF TOPIC ACHIEVEMENT", align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_y(78)
    pdf.set_font(font, "", 11)
    pdf.set_text_color(90, 102, 124)
    pdf.cell(0, 7, _safe_pdf_text(font, "Ushbu sertifikat quyidagi o'quvchiga muvaffaqiyatli yakunlagani uchun taqdim etiladi:"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(3)
    pdf.set_font(font, "B", 24)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(0, 12, _safe_pdf_text(font, student_name or "Aziz O'quvchi"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.set_draw_color(217, 159, 38)
    pdf.set_line_width(0.6)
    pdf.line(75, pdf.get_y() + 1, w - 75, pdf.get_y() + 1)

    pdf.set_y(112)
    pdf.set_font(font, "", 11)
    pdf.set_text_color(90, 102, 124)
    pdf.cell(0, 7, _safe_pdf_text(font, "Yakunlangan mavzu / Completed Topic:"), align="C", new_x="LMARGIN", new_y="NEXT")

    pdf.ln(2)
    pdf.set_fill_color(240, 246, 255)
    pdf.set_draw_color(147, 197, 253)
    pdf.set_line_width(0.5)
    pdf.rect(38, pdf.get_y(), w - 76, 18, style="FD")
    pdf.set_y(pdf.get_y() + 4)
    pdf.set_font(font, "B", 14)
    pdf.set_text_color(18, 52, 118)
    pdf.cell(0, 10, _safe_pdf_text(font, (topic_title or "English Practice")[:95]), align="C", new_x="LMARGIN", new_y="NEXT")

    safe_total = max(1, int(total or 1))
    safe_score = max(0, min(int(score or 0), safe_total))
    pct = round(safe_score / safe_total * 100)
    pdf.set_y(144)
    pdf.set_font(font, "B", 13)
    pdf.set_text_color(16, 122, 72)
    stats_line = f"Natija: {safe_score} / {safe_total} to'g'ri  ({pct}%)"
    if cefr_label and "aniqlanmagan" not in cefr_label.lower():
        stats_line += f"   |   Daraja: {cefr_label}"
    pdf.cell(0, 8, _safe_pdf_text(font, stats_line), align="C", new_x="LMARGIN", new_y="NEXT")

    today_str = datetime.date.today().strftime("%d.%m.%Y")
    cert_id = f"ZTE-{tg_id or 1000}-{stamp}"

    pdf.set_y(168)
    pdf.set_draw_color(190, 200, 215)
    pdf.line(35, 178, 95, 178)
    pdf.line(w - 95, 178, w - 35, 178)

    pdf.set_font(font, "B", 10.5)
    pdf.set_text_color(20, 42, 86)
    pdf.set_xy(35, 171)
    pdf.cell(60, 6, today_str, align="C")
    pdf.set_xy(w - 95, 171)
    pdf.cell(60, 6, "Zulayho Ustoz", align="C")

    pdf.set_font(font, "", 8.5)
    pdf.set_text_color(100, 116, 139)
    pdf.set_xy(35, 179.5)
    pdf.cell(60, 5, "Berilgan sana / Date", align="C")
    pdf.set_xy(105, 176)
    pdf.cell(w - 210, 5, f"Sertifikat ID: {cert_id}", align="C")
    pdf.set_xy(w - 95, 179.5)
    pdf.cell(60, 5, "Akademiya asoschisi va ustoz", align="C")

    pdf.output(str(out_path))
    return out_path
