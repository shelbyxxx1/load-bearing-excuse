"""Load-Bearing Excuse entry.

Writes the one-line excuse to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), per the bounty gate of 1-200 UTF-8 characters.
"""

import os

LINE = (
    "I called it temporary, but three services now parse its typo, "
    "so fixing the spelling would be the breaking change."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
