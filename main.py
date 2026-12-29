#!/usr/bin/env python3
"""Your Keys Locked Themselves Inside - One-Sentence Excuse.

Writing V2.1 pass. Candidates across different comic mechanisms:
  grievance   "You left us on the hook by the door for six years, so
               this morning we finally took the day off you kept
               promising us."
  ritual      "We heard you pat every pocket twice, say 'keys, phone,
               wallet' out loud, and still walk out holding only the
               phone and wallet."
  wounded     "After nine years of being dropped in the same chipped
               bowl, we decided to see if you'd notice us before the
               door clicked, and you did, just one click too late."
  deadpan     "In our defense, you slammed the door, heard us jingle
               on the hook, and chose to interpret that as a goodbye."
  cat         "The cat knocked us off the counter at dawn, and
               frankly the kitchen floor has treated us better than
               your coat pocket ever did."
  strike      "We are not locked in, we are on strike until the spare
               key stops living under the mat like a secret everyone
               on the street knows."
  list        "You grabbed the recycling, the umbrella, and a banana
               for the road, so we assumed the one thing that opens
               the door was optional today."
  staff       "Every morning you call us 'the keys' like we're staff,
               so today we stayed home like staff on a Sunday."

Pairwise tournament: ritual beats grievance (concrete pocket-pat
ritual over generic day-off), beats list (the recited checklist is
the sharper everyday detail), beats deadpan in the final (the
jingle line is neat, but the checklist names the exact morning
ceremony every reader has performed and still failed). Punchline
lands on the final words: only the phone and wallet made it out.

Gate: validate() enforces the brief before anything is written -- a
single sentence of 1-280 chars on one line, no surrounding
whitespace, UTF-8 encodable -- and main() reads the written file
back and asserts it matches ENTRY exactly. Writes the keys' excuse
to /output/entry.txt, falling back to entry.txt next to this file
when /output is not writable. Stdlib only.
"""

import os
import sys

ENTRY = (
    "We watched you pat every pocket twice, recite 'keys, phone, "
    "wallet' like a spell, and still walk out holding only the "
    "phone and wallet."
)


def validate(entry: str) -> None:
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 280, f"entry must be 1-280 chars, got {len(entry)}"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert entry.endswith("."), "entry must be one finished sentence"
    assert entry.count(". ") == 0, "entry must be a single sentence"
    entry.encode("utf-8")  # raises if not encodable


def write_entry(entry: str) -> str:
    """Write to /output/entry.txt, else entry.txt beside this file."""
    candidates = [
        os.path.join("/output", "entry.txt"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    ]
    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(entry + "\n")
            return path
        except OSError as exc:  # /output missing or not writable -> fallback
            last_error = exc
            continue
    raise OSError(f"could not write entry.txt anywhere: {last_error}")


def main() -> int:
    validate(ENTRY)
    path = write_entry(ENTRY)
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "written file does not match ENTRY"
    assert written.rstrip("\n") == ENTRY, "entry mismatch after read-back"
    print(ENTRY)
    print(f"{len(ENTRY)} chars")
    print(f"written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
