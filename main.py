"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: 1 to 180 characters, UTF-8 text.
"""

import os

MAX_CHARS = 180  # competition gate: entry must be 1-180 characters

LINE = (
    "I moved the backups to /tmp to save 400 GB. /tmp is wiped at 03:00 "
    "every night, which is when the backup job runs, so technically the "
    "backups deleted themselves."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
