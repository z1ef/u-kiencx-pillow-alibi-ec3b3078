"""The Pillow's Alibi: one funny line, version 2.

The pillow takes the stand as a witness, not the culprit. It reports
exactly what its owner did at 3 AM, then turns the blame around in
the last beat: the delay was an order, and the pillow obeyed it.

The program writes that single line to entry.txt in the output
directory and nothing else. It reads no input, opens no network
connection, and produces the same bytes on every run.
"""

import os

# The testimony, kept as plain ASCII so the character count and the
# byte count agree. One sentence: the witness detail first, the
# reversal last, so the laugh lands on the final words.
TESTIMONY = (
    "Your Honor, at 3 AM he flipped me to the cool side, "
    "whispered 'hide me till noon,' and smiled; "
    "I didn't make him late, I obeyed him."
)


def entry_path():
    """Return where entry.txt belongs for this run."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def write_alibi():
    """Write the pillow's alibi, followed by one newline."""
    text = TESTIMONY + "\n"
    with open(entry_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    """Entry point: file the testimony and stop."""
    write_alibi()


if __name__ == "__main__":
    main()
