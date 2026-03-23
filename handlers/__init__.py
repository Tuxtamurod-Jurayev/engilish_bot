from telegram.ext import Application, CommandHandler, MessageHandler, filters

from handlers.messages import accent_command, help_command, start_command, text_message


def register_handlers(application: Application) -> None:
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("accent", accent_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_message))

