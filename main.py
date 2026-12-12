import asyncio
import json
import argparse
from pathlib import Path

from pptx_parser import extract_slides
from gemini_client import create_model, explain_slide


def parse_arguments():
    """Parse command line arguments."""

    parser = argparse.ArgumentParser(
        description="Explain PowerPoint slides using Gemini AI."
    )

    parser.add_argument(
        "file_path",
        type=Path,
        help="Path to the PowerPoint file"
    )

    args = parser.parse_args()

    if args.file_path.suffix.lower() != ".pptx":
        parser.error("The input file must be a .pptx file")

    if not args.file_path.is_file():
        parser.error("The input file does not exist")

    return args


def save_results(file_path, results):
    """Save slide explanations to a JSON file."""

    output_path = Path(file_path).with_suffix(".json")

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    print(f"Results saved to: {output_path}")


async def main():
    args = parse_arguments()
    file_path = args.file_path

    model = create_model()
    slides = extract_slides(str(file_path))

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