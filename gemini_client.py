import os
import logging
import google.generativeai as genai
from faq_data import build_faq_context

logger = logging.getLogger(__name__)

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
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError("GEMINI_API_KEY environment variable is not set.")
    genai.configure(api_key=api_key)
    logger.info("Gemini client initialised.")


def _get_model() -> genai.GenerativeModel:
    return genai.GenerativeModel(
        model_name="gemini-2.5-flash-lite",
        system_instruction=SYSTEM_PROMPT,
        generation_config=genai.GenerationConfig(
            temperature=0.2,
            max_output_tokens=512,
            top_p=0.8,
        ),
    )


async def ask_gemini(user_question: str) -> str:
    try:
        model = _get_model()
        response = await model.generate_content_async(user_question)
        return response.text.strip()
    except Exception:
        logger.exception("Gemini API error for question: %s", user_question[:80])
        return (
            "Sorry, I'm having trouble reaching my knowledge base right now. "
            "Please try again in a moment or contact support@aurencars.online."
        )
