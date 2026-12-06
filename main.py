"""Entry generator for u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.

Writes the competition entry to /output/entry.txt (override with the
ENTRY_OUTPUT environment variable). Python 3 standard library only,
deterministic: the same input always produces the same bytes.
"""

import os

ENTRY = 'By 2027 my AI writes the first draft, reviews my code and files my expenses, while I just attend meetings to apologise for what it shipped.'

MAX_CHARS = 140


def self_check():
    """Enforce the kit gate on ENTRY before writing anything.

    Returns the validated entry text.
    """
    if not isinstance(ENTRY, str):
        raise ValueError("ENTRY must be a string")
    ENTRY.encode("utf-8")  # raises if not valid UTF-8-encodable text
    if ENTRY != ENTRY.strip():
        raise ValueError("ENTRY has leading or trailing whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if "  " in ENTRY:
        raise ValueError("ENTRY contains consecutive spaces")
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in ENTRY):
        raise ValueError("ENTRY contains control characters")
    if not any(c.isalnum() for c in ENTRY):
        raise ValueError("ENTRY must contain at least one word character")
    # The scorer gates on the whole file, ENTRY plus the trailing newline.
    content = ENTRY + "\n"
    if not 1 <= len(content) <= MAX_CHARS:
        raise ValueError(
            "entry file would be %d chars, limit is %d" % (len(content), MAX_CHARS)
        )
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be only whitespace")
    return ENTRY


def main():
    text = self_check()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    if os.path.isdir(out_path):
        raise SystemExit(f"ENTRY_OUTPUT {out_path!r} is a directory")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
