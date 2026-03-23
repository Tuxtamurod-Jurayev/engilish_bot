from __future__ import annotations

import re


SMART_QUOTES = str.maketrans(
    {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
    }
)

UNSUPPORTED_CHARS_RE = re.compile(r"[^A-Za-z0-9\s.,!?'\-\"]+")
SPACE_RE = re.compile(r"\s+")
VALID_ENGLISH_RE = re.compile(r"^[A-Za-z0-9\s.,!?'\-\"]+$")
HAS_LETTER_RE = re.compile(r"[A-Za-z]")


def clean_english_text(text: str) -> str:
    normalized = text.translate(SMART_QUOTES).replace("\n", " ").strip()
    normalized = UNSUPPORTED_CHARS_RE.sub(" ", normalized)
    normalized = SPACE_RE.sub(" ", normalized)
    return normalized.strip()


def is_valid_english_text(text: str) -> bool:
    if not text:
        return False

    if len(text) > 300:
        return False

    if not VALID_ENGLISH_RE.fullmatch(text):
        return False

    return bool(HAS_LETTER_RE.search(text))

