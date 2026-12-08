"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: 1 to 180 characters, UTF-8 text, single line.
Entry as built: 136 characters, verified by running main.py.
"""

import os

MAX_CHARS = 180  # competition gate: entry must be 1-180 characters

LINE = (
    "I deleted the staging database to save $12 a month. "
    "Staging was production. "
    "Production is now $12 cheaper and 2.1 million users lighter."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
