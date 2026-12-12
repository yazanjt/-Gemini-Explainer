import os
import google.generativeai as genai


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


def explain_slide(model, slide_text):
    """Send slide content to Gemini and return the explanation."""

    prompt = build_prompt(slide_text)
    response = model.generate_content(prompt)

    return response.text