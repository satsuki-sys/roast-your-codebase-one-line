"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast line about a messy codebase
to /output/entry.txt (1-180 chars, one line, no second sentence).
"""

import os

ROAST = (
    "Every function is called do_stuff, do_stuff2, or do_stuff_final, "
    "and do_stuff_final is the one that drops the production database."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
