from __future__ import annotations

import httpx
from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/api/dictionary", tags=["dictionary"])

DICTIONARY_API_URL = "https://api.dictionaryapi.dev/api/v2/entries/en/{word}"


def _normalize_entry(raw: dict) -> dict:
    phonetic_text = raw.get("phonetic") or ""
    audio_url = ""
    for p in raw.get("phonetics", []):
        if not phonetic_text and p.get("text"):
            phonetic_text = p["text"]
        if not audio_url and p.get("audio"):
            audio_url = p["audio"]

    meanings = []
    for m in raw.get("meanings", [])[:3]:
        defs = []
        for d in m.get("definitions", [])[:2]:
            defs.append(
                {
                    "definition": d.get("definition", ""),
                    "example": d.get("example", ""),
                }
            )
        meanings.append(
            {
                "part_of_speech": m.get("partOfSpeech", ""),
                "synonyms": m.get("synonyms", [])[:5],
                "definitions": defs,
            }
        )

    return {
        "word": raw.get("word", ""),
        "phonetic": phonetic_text,
        "audio_url": audio_url,
        "source": "dictionaryapi.dev",
        "meanings": meanings,
    }


@router.get("/{word}")
async def lookup_word(word: str):
    clean_word = word.strip().lower()
    if not clean_word or not clean_word.replace("-", "").isalpha():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Iltimos, faqat inglizcha so'z kiriting",
        )

    url = DICTIONARY_API_URL.format(word=clean_word)
    try:
        async with httpx.AsyncClient(timeout=8.0) as client:
            resp = await client.get(url, headers={"User-Agent": "LinguaPeakEdu/1.0"})
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Lug'at API bilan aloqa uzildi",
        ) from exc

    if resp.status_code == 404:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="So'z lug'atda topilmadi")
    if resp.status_code != 200:
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Lug'at xizmati xatosi")

    payload = resp.json()
    if not isinstance(payload, list) or not payload:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ma'lumot topilmadi")

    return _normalize_entry(payload[0])
