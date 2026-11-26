"""Entry for the make.fun bounty "Name the Robot Band".

Writes one funny robot band name plus a few words on its hit song to
/output/entry.txt, then verifies the written file against the gate:
1-200 characters, exactly one line, no leading/trailing whitespace,
no trailing newline.
"""

import os

ENTRY = 'The Roomba Tones \u2014 hit single "Suck It Up".'
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate checks on the entry itself, before writing.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Re-read from disk and verify it matches exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, (
        f"written file does not match entry: "
        f"wrote {len(written)} chars, entry is {len(ENTRY)}"
    )
    assert 1 <= len(written) <= 200, "written length out of range"
    assert "\n" not in written, "written file is not a single line"

    print(f"OK: wrote {len(written)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
