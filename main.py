import asyncio
import json
import argparse
import logging
from pathlib import Path

from pptx_parser import extract_slides
from gemini_client import create_model, explain_slide


MAX_CONCURRENT_REQUESTS = 3

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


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


async def process_slide(model, slide, semaphore):
    """Process a single slide without crashing the full run."""

    result = {
        "slide_number": slide["slide_number"],
        "text": slide["text"],
        "explanation": None
    }

    async with semaphore:
        try:
            logging.info(
                f"Processing slide {slide['slide_number']}"
            )

            result["explanation"] = await explain_slide(
                model,
                slide["text"]
            )

        except asyncio.TimeoutError:
            logging.error(
                f"Slide {slide['slide_number']}: Request timed out"
            )

            result["error"] = "Request timed out"

        except Exception as error:
            logging.error(
                f"Slide {slide['slide_number']}: "
                f"{type(error).__name__}"
            )

            result["error"] = type(error).__name__

    return result


async def main():
    args = parse_arguments()
    file_path = args.file_path

    slides = extract_slides(str(file_path))

    if not slides:
        save_results(file_path, [])
        return

    model = create_model()

    semaphore = asyncio.Semaphore(
        MAX_CONCURRENT_REQUESTS
    )

    tasks = [
        process_slide(model, slide, semaphore)
        for slide in slides
    ]

    results = await asyncio.gather(*tasks)

    save_results(file_path, results)


if __name__ == "__main__":
    asyncio.run(main())