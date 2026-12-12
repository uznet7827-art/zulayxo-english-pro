from __future__ import annotations

import csv
import io
import re
from pathlib import Path
from typing import Any

from docx import Document
from openpyxl import Workbook, load_workbook
from pypdf import PdfReader

from ..config import BASE_DIR
from .pdf_gen import generate_quiz_sample_pdf

TMP_TPL_DIR = BASE_DIR / "tmp_files" / "templates"

SAMPLE_TXT = """1. Choose the correct collocation: Heavy rain caused ___ traffic congestion across the city.
A) tall
B) heavy
C) loud
D) hard
Javob: B
Izoh: Tirbandlik va yomg'ir bilan 'heavy traffic' ishlatiladi.

2. Scarcely ___ the room when the phone rang.
A) *had she entered
B) she had entered
C) entered she
D) did she had entered
Izoh: 'Scarcely ... when' gap boshida kelganda inversiya ishlatiladi.

3. In semantics, 'tulip' is a ___ of the word 'flower'.
A) hypernym
B) *hyponym
C) metonym
D) homophone
Izoh: Tor ma'nodagi so'z umumiy so'zga nisbatan hyponym bo'ladi.
"""

AI_QUIZ_PROMPT = """Mengа ingliz tili (CEFR B2-C1 / IELTS / Idiomlar & Grammatika) bo'yicha 15 ta test savolini AYNAN mana shu formatda tuzib ber (qo'shimcha izohsiz):

1. Savol matni?
A) birinchi variant
B) ikkinchi variant
C) uchinchi variant
D) to'rtinchi variant
Javob: B
Izoh: qisqa o'zbekcha izoh (150 belgidan oshmasin)

Qoidalar:
- Har bir savol 280 belgidan, har bir variant 90 belgidan oshmasin.
- Har bir savolda 4 ta variant (A, B, C, D) va aniq bitta 'Javob: X' qatori bo'lsin.
- Mavzu: [SHU YERGA MAVZUNI YOZING, masalan: Conditionals & Inversion]"""


def _ensure_tpl_dir() -> Path:
    TMP_TPL_DIR.mkdir(parents=True, exist_ok=True)
    return TMP_TPL_DIR


def build_txt_template() -> Path:
    out = _ensure_tpl_dir() / "ZulayxoBot_Quiz_Shablon.txt"
    out.write_text(SAMPLE_TXT, encoding="utf-8")
    return out


def build_pdf_template() -> Path:
    return generate_quiz_sample_pdf(SAMPLE_TXT.splitlines())


def build_docx_template() -> Path:
    out = _ensure_tpl_dir() / "ZulayxoBot_Quiz_Shablon.docx"
    doc = Document()
    doc.add_heading("Zulayxo English — Quiz Shablon (.docx)", level=1)
    doc.add_paragraph(
        "To'g'ri javobni 'Javob: B' qatori, variant oldidagi * belgisi yoki Word'da Qalin (Bold) / Sariq rang bilan belgilashingiz mumkin."
    )
    for block in SAMPLE_TXT.strip().split("\n\n"):
        for line in block.splitlines():
            p = doc.add_paragraph()
            run = p.add_run(line)
            if line.startswith(("B) heavy", "A) *had")):
                run.bold = True
    doc.save(str(out))
    return out


def build_xlsx_template() -> Path:
    out = _ensure_tpl_dir() / "ZulayxoBot_Quiz_Shablon.xlsx"
    wb = Workbook()
    ws = wb.active
    ws.title = "Savollar"
    ws.append(["Savol", "A", "B", "C", "D", "Javob", "Izoh"])
    ws.append([
        "Heavy rain caused ___ traffic congestion across the city.",
        "tall",
        "heavy",
        "loud",
        "hard",
        "B",
        "Tirbandlik uchun 'heavy traffic' ishlatiladi.",
    ])
    ws.append([
        "Scarcely ___ the room when the phone rang.",
        "had she entered",
        "she had entered",
        "entered she",
        "did she had entered",
        "A",
        "Inversiya: Scarcely had + S + V3.",
    ])
    wb.save(str(out))
    return out


_Q_START_RE = re.compile(r"^\s*(?:savol\s*\d+|\d+\s*[.)\]-])\s*(.+)$", re.IGNORECASE)
_OPT_RE = re.compile(r"^\s*(\*?)\s*([A-Da-d])\s*[).:\]-]\s*(\*?)\s*(.+)$")
_BULLET_OPT_RE = re.compile(r"^\s*(\*)\s+(.+)$")
_ANS_RE = re.compile(r"^\s*(?:javob|answer|correct|to['‘’`]?g['‘’`]?ri\s+javob|key)\s*[:=\-]?\s*([A-Da-d1-4])\b", re.IGNORECASE)
_EXPL_RE = re.compile(r"^\s*(?:izoh|explanation|note|sharh)\s*[:=\-]\s*(.+)$", re.IGNORECASE)


def _normalize_question(
    prompt: str,
    options: list[str],
    correct_idx: int | None,
    explanation: str,
) -> dict[str, Any] | None:
    clean_prompt = re.sub(r"\s+", " ", prompt).strip()
    clean_opts = [re.sub(r"\s+", " ", o).strip() for o in options if o and o.strip()]
    if not clean_prompt or len(clean_opts) < 2:
        return None
    if len(clean_opts) > 4:
        clean_opts = clean_opts[:4]
    idx = 0 if correct_idx is None or correct_idx < 0 or correct_idx >= len(clean_opts) else correct_idx
    return {
        "prompt": clean_prompt[:295],
        "options": [o[:98] for o in clean_opts],
        "correct_index": idx,
        "explanation": re.sub(r"\s+", " ", explanation).strip()[:195],
    }


def parse_quiz_from_lines(lines: list[tuple[str, bool]]) -> list[dict[str, Any]]:
    """
    lines: list of (line_text, is_marked_correct_by_style)
    Supports:
      - '1. Question?' + A) ... B) ... + 'Javob: B'
      - '*' before option letter or text
      - Bold/highlighted line in Word (.docx)
      - 'Izoh: ...' line
    """
    questions: list[dict[str, Any]] = []
    cur_prompt = ""
    cur_opts: list[str] = []
    cur_correct: int | None = None
    cur_expl = ""
    opt_letters = ["A", "B", "C", "D"]

    def flush() -> None:
        nonlocal cur_prompt, cur_opts, cur_correct, cur_expl
        q = _normalize_question(cur_prompt, cur_opts, cur_correct, cur_expl)
        if q:
            questions.append(q)
        cur_prompt = ""
        cur_opts = []
        cur_correct = None
        cur_expl = ""

    for raw_line, style_correct in lines:
        line = raw_line.strip()
        if not line:
            if cur_prompt and len(cur_opts) >= 2:
                flush()
            continue

        if "|" in line:
            parts = [p.strip() for p in line.split("|") if p.strip()]
            if len(parts) >= 3:
                flush()
                p_opts: list[str] = []
                p_correct: int | None = None
                for idx, raw_opt in enumerate(parts[1:5]):
                    if raw_opt.startswith("*") or raw_opt.endswith("*"):
                        p_opts.append(raw_opt.strip("*").strip())
                        if p_correct is None:
                            p_correct = idx
                    else:
                        p_opts.append(raw_opt)
                p_expl = parts[5] if len(parts) > 5 else ""
                q = _normalize_question(parts[0], p_opts, p_correct, p_expl)
                if q:
                    questions.append(q)
                continue

        ans_match = _ANS_RE.match(line)
        if ans_match and cur_prompt:
            token = ans_match.group(1).upper()
            if token in opt_letters:
                cur_correct = opt_letters.index(token)
            elif token.isdigit():
                cur_correct = int(token) - 1
            continue

        expl_match = _EXPL_RE.match(line)
        if expl_match and cur_prompt:
            cur_expl = expl_match.group(1).strip()
            continue

        opt_match = _OPT_RE.match(line)
        if opt_match and cur_prompt:
            star1, letter, star2, opt_text = opt_match.groups()
            clean_opt = opt_text.strip()
            if clean_opt.endswith("*") and len(clean_opt) > 1:
                clean_opt = clean_opt[:-1].strip()
                is_star = True
            else:
                is_star = bool(star1 or star2 or style_correct)
            idx = len(cur_opts)
            if idx < 4:
                cur_opts.append(clean_opt)
                if is_star and cur_correct is None:
                    cur_correct = idx
            continue

        q_match = _Q_START_RE.match(line)
        if q_match:
            if cur_prompt and len(cur_opts) >= 2:
                flush()
            elif cur_prompt and not cur_opts:
                flush()
            cur_prompt = q_match.group(1).strip()
            continue

        bullet_match = _BULLET_OPT_RE.match(line)
        if bullet_match and cur_prompt and len(cur_opts) < 4:
            idx = len(cur_opts)
            cur_opts.append(bullet_match.group(2).strip())
            if cur_correct is None:
                cur_correct = idx
            continue

        # Fallback: unnumbered line without options yet starts or continues a question
        if not cur_opts:
            cur_prompt = f"{cur_prompt} {line}".strip() if cur_prompt else line
        elif cur_expl:
            cur_expl = f"{cur_expl} {line}".strip()
        else:
            # New unnumbered question after previous complete question
            flush()
            cur_prompt = line

    flush()
    return questions[:200]


def parse_quiz_from_text(text: str) -> list[dict[str, Any]]:
    return parse_quiz_from_lines([(ln, False) for ln in text.splitlines()])


def _parse_csv_bytes(data: bytes) -> list[dict[str, Any]]:
    decoded = data.decode("utf-8", errors="ignore")
    reader = csv.reader(io.StringIO(decoded))
    rows = list(reader)
    if not rows:
        return parse_quiz_from_text(decoded)
    questions = _parse_tabular_rows(rows)
    return questions if questions else parse_quiz_from_text(decoded)


def _parse_tabular_rows(rows: list[list[Any]]) -> list[dict[str, Any]]:
    questions: list[dict[str, Any]] = []
    letters = {"A": 0, "B": 1, "C": 2, "D": 3}

    for row_idx, row in enumerate(rows):
        cells = [str(c).strip() if c is not None else "" for c in row]
        if not any(cells):
            continue
        first_low = cells[0].lower()
        if row_idx == 0 and first_low in {"savol", "question", "prompt", "№", "#"}:
            continue

        # Expect at least Question, Opt1, Opt2
        if len(cells) < 3 or not cells[0]:
            continue
        prompt = cells[0]
        opts: list[str] = []
        answer_raw = ""
        expl = ""

        # Support [Savol, A, B, C, D, Javob, Izoh] OR [Savol, A, B, C, Javob]
        for cell in cells[1:5]:
            if cell:
                opts.append(cell)
        if len(cells) >= 6:
            answer_raw = cells[5].strip().upper()
        if len(cells) >= 7:
            expl = cells[6].strip()

        correct_idx: int | None = None
        if answer_raw in letters:
            correct_idx = letters[answer_raw]
        elif answer_raw.isdigit() and 1 <= int(answer_raw) <= len(opts):
            correct_idx = int(answer_raw) - 1
        else:
            for i, o in enumerate(opts):
                if o.startswith("*"):
                    opts[i] = o.lstrip("*").strip()
                    correct_idx = i
                    break

        q = _normalize_question(prompt, opts, correct_idx, expl)
        if q:
            questions.append(q)

    return questions[:200]


def _parse_docx_bytes(data: bytes) -> list[dict[str, Any]]:
    doc = Document(io.BytesIO(data))
    lines: list[tuple[str, bool]] = []
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            lines.append(("", False))
            continue
        # Detect bold or highlighted option text when the line looks like an option
        has_emphasis = False
        if _OPT_RE.match(text):
            non_empty_runs = [r for r in para.runs if r.text.strip()]
            if non_empty_runs and all(
                r.bold or (r.font and r.font.highlight_color is not None)
                for r in non_empty_runs
            ):
                has_emphasis = True
        lines.append((text, has_emphasis))

    parsed = parse_quiz_from_lines(lines)
    if parsed:
        return parsed

    # Fallback: check Word tables if questions were laid out in table rows
    for table in doc.tables:
        table_rows = [[cell.text.strip() for cell in row.cells] for row in table.rows]
        parsed.extend(_parse_tabular_rows(table_rows))
    return parsed[:200]


def _parse_xlsx_bytes(data: bytes) -> list[dict[str, Any]]:
    wb = load_workbook(io.BytesIO(data), data_only=True)
    ws = wb.active
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    return _parse_tabular_rows(rows)


def _parse_pdf_bytes(data: bytes) -> list[dict[str, Any]]:
    reader = PdfReader(io.BytesIO(data))
    full_text = "\n".join(page.extract_text() or "" for page in reader.pages)
    return parse_quiz_from_text(full_text)


def parse_quiz_bytes(filename: str, data: bytes) -> list[dict[str, Any]]:
    ext = Path(filename).suffix.lower()
    if ext == ".docx":
        return _parse_docx_bytes(data)
    if ext in {".xlsx", ".xlsm"}:
        return _parse_xlsx_bytes(data)
    if ext == ".csv":
        return _parse_csv_bytes(data)
    if ext == ".pdf":
        return _parse_pdf_bytes(data)
    return parse_quiz_from_text(data.decode("utf-8", errors="ignore"))
