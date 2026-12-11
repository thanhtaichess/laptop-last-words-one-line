"""Write the laptop's one-line last words to entry.txt."""

import os
from pathlib import Path

LINE = "At 1%, I'm not flickering—I'm rolling my eyes while my fan screams for both of us."


def output_path() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def check_gate(line: str) -> None:
    """Fail loudly if the line would not pass the 1-120 character gate."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    check_gate(LINE)
    target = output_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
