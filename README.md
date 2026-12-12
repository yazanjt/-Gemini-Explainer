# Gemini-Explainer

## Description

Gemini-Explainer is a Python application that explains
PowerPoint presentations using Google's Gemini AI.

The application extracts text from slides, sends asynchronous
requests to Gemini, and saves the explanations in a JSON file.

## Features

- PowerPoint text extraction.
- Text cleaning and empty slide filtering.
- Gemini AI integration.
- Asynchronous execution using asyncio.
- Structured JSON output.
- Command-line interface using argparse.
- Input file validation.
- Request timeout.
- Retry mechanism for API rate limits.
- Concurrent request limitation.
- Per-slide error handling and logging.
- Automated system testing using pytest.

## Project Structure

```text
Gemini-Explainer/
    main.py
    pptx_parser.py
    gemini_client.py
    requirements.txt
    README.md
    .gitignore
    demo.pptx
    tests/
        test_system.py
```

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## API Configuration

Create a Gemini API key using Google AI Studio.

Set the environment variable in PowerShell:

```powershell
$env:GEMINI_API_KEY = "your-api-key"
```

Never store the API key directly in the source code.

## Usage

Run the application with a PowerPoint file:

```bash
python main.py demo.pptx
```

The application creates a JSON file with the same base name.

Display CLI help:

```bash
python main.py --help
```

## API Model

The project uses gemini-3.5-flash-lite instead of the
older gemini-pro model.

The google-generativeai package is retained to comply
with the assignment requirements, although it is deprecated.

## API Limits

Gemini offers a free tier with usage restrictions.

Limits depend on the model, project and account tier.

The application limits concurrent requests to three,
uses a 30-second timeout per attempt, and retries
rate-limit errors up to three total attempts.

Official documentation:
https://ai.google.dev/gemini-api/docs/rate-limits

## Testing

Run the automated system test:

```bash
python -m pytest -v
```

The test runs the application using demo.pptx and
verifies that a valid JSON file is generated.

A valid API key and internet connection are required.

## Author

Yazan Jaradat
Computer Science Student