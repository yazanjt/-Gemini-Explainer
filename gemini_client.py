import os
import asyncio
import logging
import google.generativeai as genai

from google.api_core.exceptions import ResourceExhausted


TIMEOUT = 30
MAX_RETRIES = 3


def create_model():
    """Configure Gemini and return the AI model."""

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is not configured")

    genai.configure(api_key=api_key)

    return genai.GenerativeModel("gemini-3.5-flash-lite")


def build_prompt(slide_text):
    """Build a prompt for explaining a slide."""

    return (
        "Explain the following slide as if teaching "
        "a beginner software developer.\n"
        "Use simple language and clear examples.\n\n"
        f"Slide content:\n{slide_text}"
    )


async def explain_slide(model, slide_text):
    """Explain a slide with timeout and retry handling."""

    prompt = build_prompt(slide_text)

    for attempt in range(MAX_RETRIES):
        try:
            response = await asyncio.wait_for(
                model.generate_content_async(
                    prompt,
                    request_options={"retry": None}
                ),
                timeout=TIMEOUT
            )

            return response.text

        except ResourceExhausted:
            if attempt == MAX_RETRIES - 1:
                raise

            delay = 2 ** (attempt + 1)

            logging.warning(
                f"Rate limit reached. Retrying in {delay} seconds."
            )

            await asyncio.sleep(delay)