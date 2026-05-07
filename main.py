import os
import logging
from dotenv import load_dotenv

from telegram.ext import Application, CommandHandler, MessageHandler, filters

from handlers import (
    start_handler,
    help_handler,
    faq_handler,
    message_handler,
    error_handler,
)
from gemini_client import init_gemini

logging.basicConfig(
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

load_dotenv()  # no-op when .env is absent (Railway production)

BOT_TOKEN = os.environ["BOT_TOKEN"]          # fail fast if missing
WEBHOOK_URL = os.environ.get("WEBHOOK_URL")  # absent → polling mode
PORT = int(os.environ.get("PORT", 8080))


def build_app() -> Application:
    init_gemini()

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("help", help_handler))
    app.add_handler(CommandHandler("faq", faq_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    app.add_error_handler(error_handler)

    return app


def main() -> None:
    app = build_app()

    if WEBHOOK_URL:
        webhook_path = "/webhook"
        full_url = f"{WEBHOOK_URL.rstrip('/')}{webhook_path}"
        logger.info("Starting in WEBHOOK mode. URL: %s  Port: %d", full_url, PORT)
        app.run_webhook(
            listen="0.0.0.0",
            port=PORT,
            url_path=webhook_path,
            webhook_url=full_url,
            drop_pending_updates=True,
        )
    else:
        logger.info("WEBHOOK_URL not set — starting in POLLING mode (local dev).")
        app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
