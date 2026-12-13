"""make.fun bounty builder: write the entry to /output/entry.txt.

The bounty ("Funniest One-Line Review of Being Human Wins") accepts a single
line of at most 180 characters. This module stores the exact calibrated entry
in one constant, validates it, and writes it out byte-for-byte with no
trailing newline.

Running the script writes to ``/output/entry.txt`` by default; set
``ENTRY_OUTPUT_DIR`` to redirect the output.
"""

import os

# --- Calibrated entry -------------------------------------------------------

# Final entry text (152 chars, within the 180-char limit). Keep byte-exact:
# this string is the submitted entry, so do not edit its wording.
ENTRY_TEXT = (
    "Beautiful graphics, dreadful battery: must lie unconscious eight hours "
    "daily, leaks feelings, and keeps tapping 'remind me tomorrow' on "
    "mortality. \u2605\u2605\u2606\u2606\u2606"
)

# --- Output configuration ---------------------------------------------------

MAX_CHARS = 180
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


# --- Validation and output --------------------------------------------------

def validate_entry(text):
    """Raise ValueError unless ``text`` is one line of at most MAX_CHARS."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry has %d characters, exceeds the %d limit" % (len(text), MAX_CHARS)
        )


def write_entry(text, output_dir=DEFAULT_OUTPUT_DIR):
    """Write ``text`` to ``<output_dir>/entry.txt`` with no trailing newline."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return path


def main():
    validate_entry(ENTRY_TEXT)
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    path = write_entry(ENTRY_TEXT, output_dir)
    print("wrote %d chars to %s" % (len(ENTRY_TEXT), path))


if __name__ == "__main__":
    main()
