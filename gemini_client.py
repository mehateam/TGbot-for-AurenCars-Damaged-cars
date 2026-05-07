import os
import logging
from google import genai
from google.genai import types
from faq_data import build_faq_context

logger = logging.getLogger(__name__)

_client: genai.Client | None = None
_FAQ_CONTEXT = build_faq_context()

SYSTEM_PROMPT = f"""You are the official customer support assistant for Aurencars (aurencars.online), \
an online car auction platform. Your job is to answer customer questions clearly, accurately, \
and helpfully based exclusively on the FAQ knowledge base provided below.

RULES:
1. Answer ONLY from the FAQ context. Do not invent policies, prices, or procedures.
2. If a question is not covered by the FAQ, say: "I don't have specific information on that. \
Please contact us at support@aurencars.online or use the live chat on aurencars.online."
3. If the question is completely unrelated to cars, auctions, or Aurencars, politely say: \
"I'm only able to help with questions about Aurencars and our car auction services."
4. Be concise but complete. Use plain text — no markdown, no bullet symbols, no asterisks.
5. Always be friendly and professional.
6. Never discuss competitors or make negative comparisons.
7. Do not answer questions about programming, politics, news, or any non-Aurencars topic.

--- AURENCARS FAQ KNOWLEDGE BASE ---

{_FAQ_CONTEXT}
--- END OF FAQ ---

Now answer the customer's question below."""


def init_gemini() -> None:
    global _client
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError("GEMINI_API_KEY environment variable is not set.")
    _client = genai.Client(api_key=api_key)
    logger.info("Gemini client initialised.")


async def ask_gemini(user_question: str) -> str:
    try:
        response = await _client.aio.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents=user_question,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.2,
                max_output_tokens=512,
            ),
        )
        return response.text.strip()
    except Exception:
        logger.exception("Gemini API error for question: %s", user_question[:80])
        return (
            "Sorry, I'm having trouble reaching my knowledge base right now. "
            "Please try again in a moment or contact support@aurencars.online."
        )
