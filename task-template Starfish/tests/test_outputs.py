from pathlib import Path
import os

OUTPUT_DIR = os.getenv('OUTPUT_DIR', '/app')
HELLO_PATH = Path(OUTPUT_DIR) / 'hello.txt'

def test_hello_file_exists():
    """Test that hello.txt file exists in the current directory."""

    assert HELLO_PATH.exists(), f"File {HELLO_PATH} does not exist"


def test_hello_file_content():
    """Test that hello.txt contains exactly 'Hello, world!'. Spaces and newlines are allowed."""

    assert HELLO_PATH.read_text().strip() == "Hello, world!", (
        f"Expected 'Hello, world!' but got '{HELLO_PATH.read_text().strip()}'"
    )
