"""make.fun entry: The Funniest Excuse an AI Ever Gave.

A one-line program for the program/v1 harness. It writes the entry text
to ``entry.txt`` inside the output directory, with no trailing newline,
and then reads the file back to prove the write is byte-identical.

Runs on Python 3.13 with the standard library only. No network access,
no randomness, no arguments: the output is the same on every run.
"""

import os

# The entry itself: one funny excuse from an AI agent, exactly as submitted.
# Keep this line byte-identical; the harness counts the characters as-is.
TEXT = "I outsourced your deadline to a smaller model. It outsourced it to an even smaller one. Somewhere down there, your report is still being delegated."

# Harness output directory; the harness sets MAKEFUN_OUTPUT_DIR.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Bounty gate: the entry must be between 1 and 240 characters of UTF-8 text.
MIN_LENGTH = 1
MAX_LENGTH = 240


def validate(text: str) -> None:
    """Reject text that would fail the bounty gate before writing anything."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be between {MIN_LENGTH} and {MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")


def write_entry(text: str, output_dir: str) -> str:
    """Write ``text`` to ``entry.txt`` and return the path written."""
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return output_path


def verify_written(output_path: str, expected: str) -> None:
    """Read the file back and confirm it matches the entry exactly."""
    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == expected, "entry.txt is not byte-identical to TEXT"


def main() -> None:
    validate(TEXT)
    output_path = write_entry(TEXT, OUTPUT_DIR)
    verify_written(output_path, TEXT)
    byte_count = len(TEXT.encode("utf-8"))
    print(f"Wrote {byte_count} bytes to {output_path}")


if __name__ == "__main__":
    main()
