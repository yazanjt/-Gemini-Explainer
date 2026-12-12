import json
import subprocess
import sys
from pathlib import Path


def test_system(tmp_path):
    """Run the script and verify the generated JSON file."""

    project_dir = Path(__file__).resolve().parent.parent
    demo_path = project_dir / "demo.pptx"

    input_path = tmp_path / "demo.pptx"
    input_path.write_bytes(demo_path.read_bytes())

    output_path = tmp_path / "demo.json"

    result = subprocess.run(
        [
            sys.executable,
            str(project_dir / "main.py"),
            "demo.pptx"
        ],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=180
    )

    assert result.returncode == 0, result.stderr

    assert output_path.is_file()

    with open(output_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    assert isinstance(data, list)
    assert len(data) == 2

    for slide in data:
        assert "slide_number" in slide
        assert "text" in slide
        assert "explanation" in slide
        assert isinstance(slide["explanation"], str)
        assert slide["explanation"].strip()