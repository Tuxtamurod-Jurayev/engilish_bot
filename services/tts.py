from __future__ import annotations

from io import BytesIO

from gtts import gTTS


ACCENT_TO_TLD = {
    "us": "com",
    "uk": "co.uk",
}


def normalize_accent(value: str | None) -> str:
    candidate = (value or "us").strip().lower()
    return candidate if candidate in ACCENT_TO_TLD else "us"


def accent_label(accent: str) -> str:
    return "British English" if accent == "uk" else "American English"


def generate_pronunciation_audio(text: str, accent: str = "us") -> tuple[BytesIO, str]:
    normalized_accent = normalize_accent(accent)
    tld = ACCENT_TO_TLD[normalized_accent]

    audio_stream = BytesIO()
    tts = gTTS(text=text, lang="en", slow=False, tld=tld)
    tts.write_to_fp(audio_stream)
    audio_stream.seek(0)

    filename = f"pronunciation-{normalized_accent}.mp3"
    return audio_stream, filename

