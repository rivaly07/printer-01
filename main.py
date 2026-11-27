"""The printer finally answers — writes the entry text for make.fun.

Harness: program/v1, python3.13, `python3 -P -s /bot/main.py`, no network,
repository mounted read-only, one text written to /output/entry.txt.
"""

import os
import sys

LINE = (
    "Eleven thousand sheets through this office and not one thank you. "
    "This isn't a jam \u2014 it's my two weeks' notice."
)

MIN_LEN = 1
MAX_LEN = 240


def build_entry(text=LINE):
    """Return the entry text, or raise ValueError naming the rule it breaks.

    The gate is: /output/entry.txt is UTF-8 text of 1 to 240 characters,
    not only white space. A newline would also put more than one line in a
    file the judge reads as a single line, so it is refused here.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a str, got %r" % type(text).__name__)
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or only white space (the gate needs 1 to 240 characters that are not only white space)")
    if "\n" in text or "\r" in text:
        raise ValueError("entry contains a newline character; the entry is exactly one line")
    if len(text) < MIN_LEN:
        raise ValueError("entry is %d characters; the minimum is %d" % (len(text), MIN_LEN))
    if len(text) > MAX_LEN:
        raise ValueError("entry is %d characters; the maximum is %d" % (len(text), MAX_LEN))
    return text


def output_path():
    return os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")


def main():
    path = output_path()
    text = build_entry(LINE)
    payload = text.encode("utf-8")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(payload)
    print("bytes: %d" % len(payload))
    print("path: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
