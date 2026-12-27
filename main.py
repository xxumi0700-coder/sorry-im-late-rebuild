"""One-line excuse for replying late.

Writes the excuse to /output/entry.txt for the make.fun judge.
The line stays well under the 160-character gate.
"""

import os

SENTENCE = "Sorry I'm late — I left on time, then remembered who I was meeting."

MAX_CHARS = 160

OUTPUT_PATH = "/output/entry.txt"


def excuse() -> str:
    """Return the excuse, checked against the competition gate."""
    line = SENTENCE.strip()
    if not line:
        raise ValueError("excuse must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, gate allows {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the excuse to the judge's output file and return it."""
    line = excuse()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return line


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
