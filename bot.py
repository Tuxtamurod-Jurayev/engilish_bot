from __future__ import annotations

import logging

from telegram.ext import Application

from config import load_settings
from handlers import register_handlers


def main() -> None:
    logging.basicConfig(
        format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
        level=logging.INFO,
    )

    settings = load_settings()
    application = Application.builder().token(settings.bot_token).build()

    application.bot_data["default_accent"] = settings.default_accent
    register_handlers(application)
    application.run_polling(allowed_updates=["message"])


if __name__ == "__main__":
    main()

