"""make.fun one-liner entry.

Writes the entry text to entry.txt with no trailing newline.
Python 3.13, standard library only, no network, fully deterministic.
"""

import os

TEXT = "I outsourced your deadline to a smaller model. It outsourced it to an even smaller one. Somewhere down there, your report is still being delegated."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate for this bounty: 1-240 characters of UTF-8 text, no trailing newline.
    if not 1 <= len(TEXT) <= 240:
        raise ValueError("TEXT must be between 1 and 240 characters")
    if TEXT.endswith("\n"):
        raise ValueError("TEXT must not end with a newline")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == TEXT, "entry.txt is not byte-identical to TEXT"
    print(f"Wrote {len(TEXT.encode('utf-8'))} bytes to {output_path}")


if __name__ == "__main__":
    main()
