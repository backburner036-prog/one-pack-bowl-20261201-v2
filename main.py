#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the upgraded one-pack ramen recipe to /output/entry.txt.
Python 3 standard library only, deterministic, no network access.
"""

import os
import sys

ENTRY = (
    "UPGRADED ONE-PACK RAMEN\n"
    "Broth boost: 500 ml water, seasoning sachet, 1 tbsp soy sauce, "
    "1 tsp sesame oil, 1 tsp chilli crisp, 1 tsp peanut butter, "
    "1 crushed garlic clove. Simmer 2 min.\n"
    "Protein: 1 egg, soft-boiled 6.5 min, peeled; 60 g sliced sausage "
    "or chicken, seared 1 min a side.\n"
    "Veg: 1 spring onion, sliced; 30 g spinach; 4 mushrooms, sliced.\n"
    "Cook: bring broth to a rolling boil, add noodles, cook 2 min 30 sec "
    "only, stirring. Kill the heat, stir in spinach and mushrooms — "
    "residual heat wilts them.\n"
    "Build: noodles first, ladle broth, lay egg halves cut-side up, add "
    "protein, onion, lime and extra chilli crisp. Eat now.\n"
    "Variations: (1) Creamy tom yum: swap peanut butter for 2 tbsp "
    "coconut milk plus lime juice. (2) Breakfast bowl: fried egg "
    "sunny-side up, crispy bacon, a dash of hot sauce.\n"
    "Anti-soggy: (1) Undercook noodles by 30 sec — they keep cooking in "
    "hot broth. (2) Never boil veg with the noodles; add off-heat. "
    "(3) Eat within 5 min; reheat broth only, never the noodles."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


REQUIRED_MARKERS = (
    "UPGRADED ONE-PACK RAMEN",
    "Broth boost:",
    "Protein:",
    "Veg:",
    "Cook:",
    "Build:",
    "Variations:",
    "Anti-soggy:",
)


def validate(text: str) -> None:
    """Pre-write gate checks: non-empty string, 1-1000 characters, UTF-8,
    all 8 required recipe sections present, and no stray blank lines."""
    if not isinstance(text, str):
        sys.exit("error: entry is not a string")
    if not text or not text.strip():
        sys.exit("error: entry is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(text)} chars, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} range"
        )
    # The file must decode as UTF-8; reject anything that cannot round-trip.
    text.encode("utf-8")
    # Recipe structure: every required section marker must be present,
    # so a later edit cannot silently drop a whole section.
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            sys.exit(f"error: entry is missing required section {marker!r}")
    # No blank line at the start or end, and no two blank lines in a row.
    lines = text.split("\n")
    if not lines[0].strip() or not lines[-1].strip():
        sys.exit("error: entry starts or ends with a blank line")
    for i in range(len(lines) - 1):
        if not lines[i].strip() and not lines[i + 1].strip():
            sys.exit("error: entry has consecutive blank lines")


def verify() -> None:
    """Read-back verification: the file must contain exactly the entry
    plus one trailing newline, nothing more. Any mismatch is fatal."""
    try:
        with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
            content = handle.read()
    except OSError as exc:
        sys.exit(f"error: cannot read back {OUTPUT_PATH}: {exc}")
    expected = ENTRY + "\n"
    if content != expected:
        sys.exit(
            "error: read-back mismatch: "
            f"expected {expected!r}, got {content!r}"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    verify()
    print(f"wrote and verified {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
