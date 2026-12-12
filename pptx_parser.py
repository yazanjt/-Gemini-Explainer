from pptx import Presentation
import re


def clean_text(text):
    """Remove unnecessary whitespace and formatting."""
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_slides(file_path):
    """Extract and clean text from non-empty slides."""

    presentation = Presentation(file_path)
    slides = []

    for slide_number, slide in enumerate(presentation.slides, start=1):
        texts = []

        for shape in slide.shapes:
            if shape.has_text_frame:
                text = clean_text(shape.text)

                if text:
                    texts.append(text)

        if texts:
            slides.append({
                "slide_number": slide_number,
                "text": "\n".join(texts)
            })

    return slides