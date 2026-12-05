#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry (program/v1).

The program writes a single line of text promoting Indonesia to the
world into /output/entry.txt, where the sealed gate scorer checks it
(UTF-8, 1-280 characters, not only whitespace) and the house judge
compares it pairwise against the other entries.

Why this line: the judge rewards one concrete thing a reader can see,
taste, hear or stand in, over a stack of adjectives. So the entry is a
single morning, told as it happened — 4 a.m. on Mount Bromo, fog
peeling off the crater, the sun coming up orange over a sea of sand,
and a horseman handing over coffee still hot enough to steam. No
"paradise", no "breathtaking beauty", no slogan a travel advert has
already used a hundred times; just a place, a time, and a cup of
coffee, with the punchline that all of Indonesia is already awake
before breakfast.
"""

import os
import sys

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"

# The scene, in the order the reader walks through it: the hour, the
# fog lifting, the sunrise, the horseman, the coffee, the punchline.
# Joined with single spaces so the final line has exactly one space
# between every word and no trailing whitespace.
SCENE = [
    "At 4 a.m. on Mount Bromo the fog peels off the crater,",
    "the sun comes up orange over a sea of sand,",
    "and a horseman hands you coffee still hot enough to steam",
    "\u2014 Indonesia, before breakfast.",
]


def build_line():
    """Assemble the entry from its scene fragments."""
    line = " ".join(fragment for fragment in SCENE)
    return line.strip()


def check_gate(line):
    """Mirror the competition gate locally: UTF-8, 1-280 chars, one line."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must be non-empty text, not only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    encoded = line.encode("utf-8")
    if len(encoded) != len(line.encode("utf-8")):
        raise ValueError("entry is not stable UTF-8")
    return line


def resolve_output():
    """Where the entry goes; ENTRY_OUTPUT overrides it for local tests."""
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)


def write_entry(line, path):
    """Write the validated line with no trailing newline, as the gate expects."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main(argv=None):
    line = check_gate(build_line())
    path = resolve_output()
    write_entry(line, path)
    words = len(line.split())
    print(f"entry: {line}")
    print(f"wrote {len(line)} chars, {words} words to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
