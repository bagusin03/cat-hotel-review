#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one line, in a cat's voice, reviewing its human the way a guest
would review a hotel stay: the food, the bed, the staff and the service,
with the joke carried inside that one line.

Offline and deterministic: the same fixed line on every run, no network,
no randomness, no environment input.
"""

import os
import sys

LINE = (
    "One star. They billed me a pet fee, served the chef's special in a "
    "bowl on the floor, and the heated blanket was just the human, asleep."
)

# The sealed gate scores /output/entry.txt Valid only when it is UTF-8 text
# of 1 to 159 characters and not only whitespace. Enforce that here so a
# bad line fails loudly at build time instead of silently scoring 0.
MAX_CHARS = 159


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        print(
            f"entry line is {len(LINE)} chars; gate needs 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        raise SystemExit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
