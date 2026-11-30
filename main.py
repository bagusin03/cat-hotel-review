#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one line, in a cat's voice, reviewing its human the way a guest
would review a hotel stay: the food, the bed, the staff and the service,
with the joke carried inside that one line.

Offline and deterministic: the same fixed line on every run, no network,
no randomness, no environment input.
"""

import os

LINE = (
    "One star. They billed me a pet fee, served the chef's special in a "
    "bowl on the floor, and the heated blanket was just the human, asleep."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
