#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now — make.fun entry.

Writes one unforgettable word plus a punchy note of eight words or
fewer (and at most 100 characters), all inside 180 characters, to
/output/entry.txt, with a local fallback for development runs.
"""

import os

# The entry: one word, then a brief note.
# Note word count: and(1) the(2) pigeon(3) is(4) on(5) crutches(6).
ENTRY = "Carrier-pigeon — and the pigeon is on crutches."


def output_path() -> str:
    """Return /output/entry.txt when writable, else a local path."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        return os.path.join(local, "entry.txt")


def validate(entry: str) -> None:
    """Guard the contest limits before anything is written."""
    word, _, note = entry.partition(" — ")
    assert word and " " not in word, "first part must be one word"
    assert len(note.split()) <= 8, "note must be eight words or fewer"
    assert len(note) <= 100, "note must be at most 100 characters"
    assert 1 <= len(entry) <= 180, "entry must fit inside 180 characters"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
