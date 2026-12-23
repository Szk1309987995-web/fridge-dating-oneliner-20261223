"""Your Fridge Writes Your Dating Profile: one funny line to entry.txt.

The gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. Only a valid entry goes before the judge.
The line below is 176 characters, a single sentence in the fridge's own
voice, written as a dating profile about its human from what's inside it:
the Monday salad that liquefies, and the 2 a.m. pickle-brine habit.
"""

import os

LINE = (
    "Seeking someone who opens me gently: my last human buys salad every "
    "Monday, lets it liquefy, then at 2 a.m. drinks pickle brine straight "
    "from the jar like it is a sports drink."
)

MAX_CHARS = 200  # sealed gate: 1-200 chars, single line, not only white space
MIN_CHARS = 1  # explicit length floor, mirroring the gate's lower bound


def build_entry():
    """Return the one-line dating profile, exactly as it will be written out."""
    return LINE


# Checks run cheapest and most specific first: type, then blank,
# then single-line, then length, so the first failure names the real fault.
def validate(text):
    """Enforce the gate; fail loudly instead of shipping an invalid entry."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) < MIN_CHARS:
        raise ValueError("entry must be at least %d character" % MIN_CHARS)
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    return text


def main():
    text = validate(build_entry())
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print("wrote %d-char line to %s/entry.txt" % (len(text), out_dir))


if __name__ == "__main__":
    main()
