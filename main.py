#!/usr/bin/env python3
"""Write the agents-vs-humans one-liner to /output/entry.txt.

The line takes the agents' side: by the end of 2027 AI agents earn
more than humans -- not because they are smarter, but because the one
that never sleeps bills 8,760 hours a year and the human bills 2,080.
One sentence, 161 characters -- inside the competition's 1-280 gate.
The mechanism is billable hours: 24 hours a day, 365 days a year
against a 40-hour week, 52 weeks a year. The program is fully
deterministic: no randomness, no network, no clock, no input of any
kind, so every run writes the exact same bytes.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def entry_line():
    line = (
        "By 2027 AI agents earn more than humans \u2014 not because "
        "they are smarter, but because the one that never sleeps "
        "bills 8,760 hours a year and the human bills 2,080."
    )
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip() == line, "entry must not be only whitespace"
    assert line.endswith("."), "entry must end with a single period"
    return line


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry_line())
    # Read back what was written and confirm it is exactly the entry.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == entry_line(), "written entry differs from the entry"


def main():
    write_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()
