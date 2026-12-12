from __future__ import annotations

import asyncio
import hashlib
import logging
import re
from pathlib import Path
from typing import Any
from urllib.parse import quote

import edge_tts
import httpx

from ..config import BASE_DIR

logger = logging.getLogger("linguapeak.bot.vocab")
DICT_API_URL = "https://api.dictionaryapi.dev/api/v2/entries/en"
TMP_AUDIO_DIR = BASE_DIR / "tmp_files" / "audio"


async def lookup_word_with_audio(raw_word: str) -> dict[str, Any]:
    word = raw_word.strip().lower()
    clean = "".join(ch for ch in word if ch.isalpha() or ch in "-'")
    if not clean:
        return {"found": False, "word": raw_word}

    try:
        async with httpx.AsyncClient(timeout=5.0, follow_redirects=True) as client:
            res = await client.get(f"{DICT_API_URL}/{quote(clean)}")
            if res.status_code != 200:
                return {"found": False, "word": clean}
            data = res.json()
            if not isinstance(data, list) or not data:
                return {"found": False, "word": clean}
            entry = data[0]

            ipa = entry.get("phonetic") or ""
            for p in entry.get("phonetics", []):
                if not ipa and p.get("text"):
                    ipa = p["text"]

            meanings = []
            for m in entry.get("meanings", [])[:2]:
                pos = m.get("partOfSpeech", "")
                defs = m.get("definitions", [])
                if defs:
                    d0 = defs[0]
                    meanings.append(
                        {
                            "pos": pos,
                            "definition": d0.get("definition", ""),
                            "example": d0.get("example", ""),
                        }
                    )

            return {
                "found": True,
                "word": entry.get("word", clean),
                "ipa": ipa,
                "meanings": meanings,
            }
    except Exception:
        logger.debug("Dictionary lookup failed for %s", clean, exc_info=True)
        return {"found": False, "word": clean}


async def synthesize_pronunciation_mp3(text: str, voice: str = "en-GB-SoniaNeural") -> bytes | None:
    """Generate and disk-cache crisp neural English MP3 pronunciation."""
    clean_text = re.sub(r"\s+", " ", text).strip()[:200]
    if not clean_text:
        return None

    TMP_AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    cache_key = hashlib.sha1(f"{voice}:{clean_text.lower()}".encode("utf-8")).hexdigest()[:16]
    cache_file: Path = TMP_AUDIO_DIR / f"{cache_key}.mp3"
    if cache_file.exists() and cache_file.stat().st_size > 500:
        return cache_file.read_bytes()

    try:
        async def _synth() -> bytes:
            comm = edge_tts.Communicate(clean_text, voice)
            parts = [chunk["data"] async for chunk in comm.stream() if chunk["type"] == "audio"]
            return b"".join(parts)

        raw = await asyncio.wait_for(_synth(), timeout=8.0)
        if raw and len(raw) > 500:
            cache_file.write_bytes(raw)
            return raw
    except Exception:
        logger.debug("Neural TTS synthesis failed for %s", clean_text, exc_info=True)
    return None
