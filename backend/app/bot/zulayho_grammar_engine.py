"""Deterministic pedagogical expansion engines for 100 unique questions per topic."""
from __future__ import annotations

from typing import Any

# Each Grammar item: (uz_meaning, prompt_blank, correct_fill, wrongs_3, full_correct, alt_prompt_blank, wrong_sentence, expl_uz)
GrammarItem = tuple[str, str, str, list[str], str, str, str, str]

# Each Vocab item: (word, uz, def_en, ctx_blank)
VocabItem = tuple[str, str, str, str]


def _pick_distractors(pool: list[str], target: str, count: int = 3) -> list[str]:
    out: list[str] = []
    seen = {target.strip().lower()}
    for cand in pool:
        key = cand.strip().lower()
        if not key or key in seen:
            continue
        seen.add(key)
        out.append(cand.strip()[:96])
        if len(out) == count:
            break
    return out


def expand_vocab_topic(
    topic_title: str,
    anchors: list[tuple],
    lexemes: list[VocabItem],
    target_count: int = 100,
) -> list[tuple]:
    """Expand 3 anchors + 20 curated lexemes -> exact 100 unique raw questions."""
    qs: list[tuple] = list(anchors)
    seen_prompts = {q[0].strip() for q in qs}

    en_pool = [item[0] for item in lexemes]
    uz_pool = [item[1] for item in lexemes]

    def _add(prompt: str, correct: str, wrongs: list[str], expl: str) -> None:
        if len(qs) >= target_count:
            return
        p = prompt.strip()[:288]
        c = correct.strip()[:96]
        if not p or p in seen_prompts or len(wrongs) < 3:
            return
        opts_lower = {c.lower()} | {w.strip().lower() for w in wrongs[:3]}
        if len(opts_lower) < 4:
            return
        seen_prompts.add(p)
        qs.append((p, c, wrongs[:3], expl.strip()[:238]))

    # Format A: Context Gap-Fill (up to 20)
    for w, uz, _def_en, ctx in lexemes:
        wrongs = _pick_distractors(en_pool, w, 3)
        _add(ctx, w, wrongs, f"Kontekst bo'yicha to'g'ri so'z: '{w}' ({uz}).")

    # Format B: Uzbek -> English (up to 20)
    for w, uz, _def_en, _ctx in lexemes:
        wrongs = _pick_distractors(en_pool, w, 3)
        _add(
            f"Ingliz tilida «{uz}» ma'nosini beruvchi so'z/ibora qaysi?",
            w,
            wrongs,
            f"«{uz}» — inglizchada '{w}'.",
        )

    # Format C: English -> Uzbek (up to 20)
    for w, uz, _def_en, _ctx in lexemes:
        wrongs = _pick_distractors(uz_pool, uz, 3)
        _add(
            f"«{w}» so'zining o'zbekcha tarjimasi qaysi?",
            uz,
            wrongs,
            f"'{w}' so'zi «{uz}» deb tarjima qilinadi.",
        )

    # Format D: English Definition Match (up to 20)
    for w, uz, def_en, _ctx in lexemes:
        wrongs = _pick_distractors(en_pool, w, 3)
        _add(
            f"Which English word/phrase matches the definition: «{def_en}»?",
            w,
            wrongs,
            f"Ta'rifga mos javob: '{w}' ({uz}).",
        )

    # Format E: Sentence-in-Context Uzbek meaning (up to 20 -> reaches 100!)
    for w, uz, _def_en, ctx in lexemes:
        filled = ctx.replace("___", f"«{w}»")
        wrongs = _pick_distractors(uz_pool, uz, 3)
        _add(
            f"Ushbu gapda '{w}' nimani anglatadi? — {filled}",
            uz,
            wrongs,
            f"Gapdagi '{w}' so'zi «{uz}» ma'nosini bildiradi.",
        )

    return qs[:target_count]


def expand_grammar_topic(
    topic_title: str,
    anchors: list[tuple],
    items: list[tuple],
    target_count: int = 100,
) -> list[tuple]:
    """Expand 3 anchors + curated grammar stems -> exact 100 unique raw questions.

    Supports both 8-tuples:
      (prompt_blank, correct_fill, wrongs_3, alt_prompt, uz_meaning, full_correct, bad_3, expl_uz)
    and 7-tuples (where alt_prompt is itself the Uzbek whole-sentence question matching full_correct/bad_3):
      (prompt_main, correct_fill, wrongs_3, uz_alt_prompt, full_correct, bad_3, expl_uz)
    """
    norm_items: list[tuple[str, str, list[str], str, str, str, list[str], str]] = []
    for it in items:
        if len(it) == 8:
            norm_items.append(it)
        elif len(it) == 7:
            p1, c1, w3, p2, full_ok, bad3, expl = it
            uz_tag = p2.rstrip(":?! ")
            norm_items.append((p1, c1, w3, p2, uz_tag, full_ok, bad3, expl))

    qs: list[tuple] = list(anchors)
    seen_prompts = {q[0].strip() for q in qs}
    all_correct_sentences = [it[5] for it in norm_items if len(it[5]) > 12]

    def _add(prompt: str, correct: str, wrongs: list[str], expl: str) -> None:
        if len(qs) >= target_count:
            return
        p = prompt.strip()[:288]
        c = correct.strip()[:96]
        clean_wrongs = [w.strip()[:96] for w in wrongs if w.strip()]
        if not p or p in seen_prompts or len(clean_wrongs) < 3:
            return
        if len({c.lower(), *(w.lower() for w in clean_wrongs[:3])}) < 4:
            return
        seen_prompts.add(p)
        qs.append((p, c, clean_wrongs[:3], expl.strip()[:238]))

    # Pass 1: Primary Question
    for prompt_blank, correct_fill, wrongs_3, _alt, _uz, _full_ok, _bad_3, expl in norm_items:
        _add(prompt_blank, correct_fill, wrongs_3, expl)

    # Pass 2: Secondary Contrastive Question (gap-fill if ___ present, else Uzbek full-sentence choice)
    for _p, correct_fill, wrongs_3, alt_prompt, _uz, full_ok, bad_3, expl in norm_items:
        if "___" in alt_prompt:
            _add(alt_prompt, correct_fill, wrongs_3, expl)
        else:
            _add(alt_prompt, full_ok, bad_3, expl)

    # Pass 3: Uzbek -> Exact Grammatically Correct English Sentence
    for idx, (_p, _cf, _w3, alt_prompt, uz_meaning, full_ok, bad_3, expl) in enumerate(norm_items):
        if "___" in alt_prompt:
            _add(
                f"«{uz_meaning}» mazmuniga mos TO'G'RI gapni tanlang:",
                full_ok,
                bad_3,
                expl,
            )
        else:
            other_bads = [b for j, it in enumerate(norm_items) if j != idx for b in it[6]]
            picked_bads = _pick_distractors(other_bads, full_ok, 3)
            _add(
                f"Quyidagi gaplardan grammatik jihatdan TO'G'RI tuzilganini toping («{uz_meaning[:55]}»):",
                full_ok,
                picked_bads,
                expl,
            )

    # Pass 4: Error-Spotting wave 1 (bad_3[0])
    for idx, (_p, _cf, _w3, _alt, uz_meaning, full_ok, bad_3, expl) in enumerate(norm_items):
        other_ok = _pick_distractors(all_correct_sentences[idx + 1 :] + all_correct_sentences[:idx], full_ok, 3)
        _add(
            f"Qaysi gapda grammatik XATO bor? (Mavzu: «{uz_meaning[:55]}» · #{idx + 1})",
            bad_3[0],
            other_ok,
            f"Xato shakl: '{bad_3[0]}'. {expl}",
        )

    # Pass 5: Error-Spotting wave 2 (bad_3[1])
    for idx, (_p, _cf, _w3, _alt, uz_meaning, full_ok, bad_3, expl) in enumerate(norm_items):
        if len(qs) >= target_count:
            break
        if len(bad_3) > 1:
            other_ok = _pick_distractors(list(reversed(all_correct_sentences)), full_ok, 3)
            _add(
                f"Quyidagi gaplardan birida qoida buzilgan — xatoni toping («{uz_meaning[:50]}» · #{idx + 1}):",
                bad_3[1],
                other_ok,
                f"Xato variant: '{bad_3[1]}'. {expl}",
            )

    # Pass 6: Error-Spotting wave 3 (bad_3[2])
    for idx, (_p, _cf, _w3, _alt, uz_meaning, full_ok, bad_3, expl) in enumerate(norm_items):
        if len(qs) >= target_count:
            break
        if len(bad_3) > 2:
            rotated = all_correct_sentences[idx + 2 :] + all_correct_sentences[: idx + 2]
            other_ok = _pick_distractors(rotated, full_ok, 3)
            _add(
                f"Noto'g'ri tuzilgan inglizcha gapni aniqlang («{uz_meaning[:50]}» · #{idx + 1}):",
                bad_3[2],
                other_ok,
                f"Noto'g'ri gap: '{bad_3[2]}'. {expl}",
            )

    return qs[:target_count]
