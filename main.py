"""The Pillow's Alibi: one funny line.

Writes the pillow's courtroom defense for making its owner late to
/output/entry.txt. Deterministic: the same line on every run.
"""

import os

LINE = (
    "Your honor, I kept him asleep because at 3 a.m. he called me "
    "'just a cushion' — no pillow releases a hostage before an apology."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
