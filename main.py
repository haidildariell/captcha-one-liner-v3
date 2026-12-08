"""Funniest CAPTCHA One-Liner (v3) — writes one line to /output/entry.txt.

Deterministic, standard library only, no network access.
The line is the CAPTCHA speaking to the human: accusation, challenge,
then the visual evidence caught inside the crosswalk grid itself.
"""

import os

# Beat table: (key, text, joiner) — the assembler below joins them in order.
# Keys name the joke's job; joiners are the exact separators between beats.
BEAT_TABLE = [
    ("accusation", "You clicked 'I'm not a robot' faster than any human ever has.", " "),
    ("challenge", "Please select every crosswalk to prove it", " \u2014 "),
    ("evidence", "starting with square 3, where your Nike sole is still caught mid-stride.", ""),
]


def build_line(table):
    """Assemble the one-liner from the beat table, in table order."""
    parts = []
    for index, (_key, text, joiner) in enumerate(table):
        if index:
            parts.append(table[index - 1][2])
        parts.append(text)
    return "".join(parts)


LINE = build_line(BEAT_TABLE)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
