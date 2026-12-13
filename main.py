"""Print a one-line Bitcoin price call for Friday 18 December 2026."""

import os


ENTRY = (
    "$51,940 on Friday 18 December 2026: renewed spot ETF inflows "
    "trigger covering by December's crowded shorts into thin "
    "year-end liquidity."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    """Best-effort copy of the entry for file-based collection."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


def main():
    print(ENTRY)
    write_entry()


if __name__ == "__main__":
    main()
