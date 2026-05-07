import logging
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import ContextTypes
from gemini_client import ask_gemini

logger = logging.getLogger(__name__)

START_TEXT = (
    "Welcome to the Aurencars Support Bot!\n\n"
    "I can answer your questions about car auctions on aurencars.online — "
    "registration, bidding, payments, delivery, and more.\n\n"
    "Commands:\n"
    "/start — show this welcome message\n"
    "/help  — how to use this bot\n"
    "/faq   — browse common topics\n\n"
    "Or just type your question and I'll answer it right away."
)

HELP_TEXT = (
    "How to use this bot:\n\n"
    "Simply type your question in plain text. For example:\n"
    "  \"How does proxy bidding work?\"\n"
    "  \"What payment methods do you accept?\"\n"
    "  \"How long do auctions last?\"\n\n"
    "I'm powered by AI and trained on the Aurencars FAQ, so I can handle "
    "questions in your own words.\n\n"
    "For issues not covered here, contact us at support@aurencars.online "
    "or visit aurencars.online."
)

FAQ_TOPICS_TEXT = (
    "Common topics I can help with:\n\n"
    "1.  Account registration and verification\n"
    "2.  How bidding and proxy bidding work\n"
    "3.  Auction duration and anti-sniping rules\n"
    "4.  Reserve prices and no-reserve listings\n"
    "5.  Vehicle Condition Reports (VCR)\n"
    "6.  In-person inspection arrangements\n"
    "7.  Payment methods and deadlines\n"
    "8.  Buyer's premium and seller fees\n"
    "9.  What happens after you win\n"
    "10. Delivery and logistics options\n"
    "11. Bid cancellation and non-payment policy\n"
    "12. Seller verification process\n"
    "13. Dispute resolution\n"
    "14. How to list your car for auction\n"
    "15. Contact and support options\n"
    "16. Countries and regions served\n\n"
    "Just type your question and I'll answer it."
)


async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(START_TEXT)


async def help_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(HELP_TEXT)


async def faq_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(FAQ_TOPICS_TEXT)


async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_text = update.message.text
    if not user_text or not user_text.strip():
        return

    logger.info("User %s: %s", update.effective_user.id, user_text[:120])

    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action=ChatAction.TYPING,
    )

    answer = await ask_gemini(user_text.strip())
    await update.message.reply_text(answer)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error("Unhandled exception for update %s", update, exc_info=context.error)
