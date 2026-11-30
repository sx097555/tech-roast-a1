#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

Writes one roast line to /output/entry.txt (and prints it).
The line is 1-160 characters, roasting AI assistants themselves:
the assistant that caused the mess then volunteers to draft
an apology for the apology it just created.
"""

import os

LINE = (
    "My AI assistant wrote my apology email, sent it to the "
    "wrong person, then offered to draft an apology for the apology."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
