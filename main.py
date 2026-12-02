"""Standup Alibi Sprint — one-line excuse for missing the morning standup.

Writes the entry to out/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "Sorry I missed standup \u2014 my smart speaker heard 'wake me at nine' "
    "as 'wake me in June' and honestly, I respect the commitment."
)


def main() -> None:
    # The gate allows 1..180 characters; fail loudly instead of shipping
    # an entry the scorer would refuse.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, must be 1..180")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
