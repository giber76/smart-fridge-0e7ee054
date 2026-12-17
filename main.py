"""What your smart fridge judges you for at 2 AM.

Draft scoring (16 candidates): restraining-order chicken and
leftovers-pretending-to-sleep were specific but familiar; the
opinion-of-him deadpan was quotable but setup-heavy. The moth
line won on premise (family group chat, 2 AM, fourth opening),
specificity (not hungry, back for the fridge light), originality,
and a punchline that lands on the final word.

Python 3, standard library only. Writes /output/entry.txt.
"""
import os
import sys

# Second pass: cut "just" -- the turn to the moth lands faster.
LINE = (
    "Family, 2 AM, fourth opening: they're not even hungry, "
    "they're back for my light like a moth with a mortgage."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote entry.txt (%d chars)" % len(LINE), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
