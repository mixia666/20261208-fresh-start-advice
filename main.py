"""Write one line of advice for someone starting over, to /output/entry.txt.

Deterministic: the same line, byte for byte, on every run. No network,
no extra files, no randomness.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 120

ADVICE = "Finish one small thing today \u2014 a finished thing is the first proof that starting over works."


def build_line():
    """Return the advice line, ending with a newline."""
    return ADVICE + "\n"


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 120 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    line = build_line()
    validate_line(line)
    write_entry(line)
    print(line, end="")


if __name__ == "__main__":
    main()
