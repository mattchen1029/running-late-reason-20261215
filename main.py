"""The Cat Owns the Apartment

Angle: the joke escalates in threes -- a sat-on set of keys becomes a
hostage negotiation, then a ransom (tuna), then a legal transfer of
the apartment itself. The cat is not an obstacle but the landlord,
which is why the narrator is late and, frankly, powerless.

A one-line excuse for running late, featuring a cat, a tuna bribe, and a property dispute.
Writes the single entry line to /output/entry.txt (falling back to a
local output/ directory when /output is not writable). The gate for
this competition is 1-200 characters of UTF-8 text.
"""

import os

LINE = "Sorry I'm late — my cat sat on my keys and demanded a tuna bribe, a formal apology, and written confirmation that she, not I, owns the apartment."
MAX_CHARS = 200


def validate_entry_line(line):
    """Enforce the competition gate: one non-blank line, 1-200 chars."""
    assert 1 <= len(line) <= MAX_CHARS, "entry line is %d chars, outside the 1-%d gate" % (len(line), MAX_CHARS)
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError("line must be 1-%d chars, got %d" % (MAX_CHARS, len(line)))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def write_entry(line):
    """Write the validated line, preferring /output, else local output/."""
    validate_entry_line(line)
    for out_dir in ("/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(line)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = write_entry(LINE)
    print("wrote %d chars to %s" % (len(LINE), path))
    print(LINE)


if __name__ == "__main__":
    main()
