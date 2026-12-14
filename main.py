"""Write the entry line to /output/entry.txt.

One line, 25 words or fewer: a phone battery on its last 3% delivering a
brutally honest verdict on its owner's life choices. Deterministic and
stdlib-only; the same line every run.
"""

import os

LINE = (
    "I'm at 3% because you spent 47 minutes watching a stranger "
    "organize his fridge and called it research. "
    "The charger's in the other room. Again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
