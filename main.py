import asyncio

from pptx_parser import extract_slides
from gemini_client import create_model, explain_slide


async def main():
    model = create_model()

    slides = extract_slides("demo.pptx")

    tasks = [
        explain_slide(model, slide["text"])
        for slide in slides
    ]

    explanations = await asyncio.gather(*tasks)

    for slide, explanation in zip(slides, explanations):
        print(f"Slide {slide['slide_number']}:")
        print(explanation)
        print("-" * 50)


if __name__ == "__main__":
    asyncio.run(main())