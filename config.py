from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    bot_token: str
    default_accent: str = "us"


def load_settings() -> Settings:
    load_dotenv()

    bot_token = os.getenv("8576404861:AAGMIYHOCMoxdYVPvTgZ0QVG6jSTa_6uLUI", "").strip()
    default_accent = os.getenv("DEFAULT_ACCENT", "us").strip().lower() or "us"

    if not bot_token:
        raise RuntimeError("BOT_TOKEN topilmadi. Uni .env fayliga yozing.")

    if default_accent not in {"us", "uk"}:
        default_accent = "us"

    return Settings(bot_token=bot_token, default_accent=default_accent)

