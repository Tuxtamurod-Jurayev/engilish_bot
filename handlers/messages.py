from __future__ import annotations

import asyncio
import logging

from telegram import InputFile, Update
from telegram.constants import ChatAction
from telegram.ext import ContextTypes

from services.tts import accent_label, generate_pronunciation_audio, normalize_accent
from utils.text import clean_english_text, is_valid_english_text


logger = logging.getLogger(__name__)

WELCOME_TEXT = (
    "Inglizcha so'z yoki gap yuboring, men uning talaffuzini audio ko'rinishida qaytaraman.\n\n"
    "Buyruqlar:\n"
    "/accent us - American English\n"
    "/accent uk - British English\n"
    "/help - yordam"
)

INVALID_TEXT = "Iltimos, faqat ingliz tilida matn yuboring."
TTS_ERROR_TEXT = "Audio yaratishda muammo yuz berdi. Birozdan keyin yana urinib ko'ring."


def _get_user_accent(context: ContextTypes.DEFAULT_TYPE) -> str:
    accent = context.user_data.get("accent")
    if accent:
        return accent
    return normalize_accent(context.application.bot_data.get("default_accent"))


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data.setdefault(
        "accent",
        normalize_accent(context.application.bot_data.get("default_accent")),
    )
    await update.message.reply_text(WELCOME_TEXT)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(WELCOME_TEXT)


async def accent_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        current_accent = accent_label(_get_user_accent(context))
        await update.message.reply_text(
            f"Joriy talaffuz turi: {current_accent}\n\n"
            "O'zgartirish uchun /accent us yoki /accent uk yuboring."
        )
        return

    accent = normalize_accent(context.args[0])
    if accent not in {"us", "uk"}:
        await update.message.reply_text("Faqat /accent us yoki /accent uk ishlatishingiz mumkin.")
        return

    context.user_data["accent"] = accent
    await update.message.reply_text(f"Talaffuz turi yangilandi: {accent_label(accent)}")


async def text_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    raw_text = update.message.text or ""
    clean_text = clean_english_text(raw_text)

    if not is_valid_english_text(clean_text):
        await update.message.reply_text(INVALID_TEXT)
        return

    accent = _get_user_accent(context)

    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action=ChatAction.UPLOAD_AUDIO,
    )

    try:
        audio_stream, filename = await asyncio.to_thread(
            generate_pronunciation_audio,
            clean_text,
            accent,
        )
    except Exception:
        logger.exception("TTS generation failed for text: %s", clean_text)
        await update.message.reply_text(TTS_ERROR_TEXT)
        return

    await update.message.reply_audio(
        audio=InputFile(audio_stream, filename=filename),
        title=clean_text[:64],
        performer="Kinobot Pronunciation Bot",
        caption=f"Talaffuz turi: {accent_label(accent)}",
    )
