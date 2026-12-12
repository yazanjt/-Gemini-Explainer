import asyncio
import json
from pathlib import Path

from pptx_parser import extract_slides
from gemini_client import create_model, explain_slide


def save_results(file_path, results):
    """Save slide explanations to a JSON file."""

    output_path = Path(file_path).with_suffix(".json")

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print(f"Results saved to: {output_path}")


async def main():
    file_path = "demo.pptx"

    model = create_model()
    slides = extract_slides(file_path)

    tasks = [
        explain_slide(model, slide["text"])
        for slide in slides
    ]

    explanations = await asyncio.gather(*tasks)

    results = []

    for slide, explanation in zip(slides, explanations):
        results.append({
            "slide_number": slide["slide_number"],
            "text": slide["text"],
            "explanation": explanation
        })

    save_results(file_path, results)


if __name__ == "__main__":
    asyncio.run(main())