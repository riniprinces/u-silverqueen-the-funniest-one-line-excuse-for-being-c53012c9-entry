#!/usr/bin/env python3
"""Patience, Taught to the Whole Street.

Entry for "The Funniest One-Line Excuse for Being Late" (program/v1).

The program is deliberately tiny and deterministic: it writes exactly
one line of text -- an excuse a person might actually send to their
manager -- to /output/entry.txt.  No network, no randomness, no
third-party imports; only the Python standard library.

For local testing, set the OUTPUT_PATH environment variable to point
at a scratch file instead of the harness output location.
"""

import os
import sys
from pathlib import Path

# The excuse itself.  It is written as a single literal so there is no
# chance of string-joining logic altering a character.  Note the em
# dash after "late": that punctuation carries the dry, resigned tone.
EXCUSE = (
    "Sorry I'm late — I was stuck behind a learner driver "
    "whose instructor was teaching patience to the entire street."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(text):
    """Check the harness contract before anything touches disk.

    The entry must be 1-140 characters and a single line.  Raising
    here, rather than writing a bad file, keeps a broken edit from
    silently producing an invalid submission.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            "entry length %d outside %d-%d characters"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    return text


def resolve_output_path():
    """Return where the entry should be written.

    OUTPUT_PATH wins when set (local tests); otherwise the harness
    default of /output/entry.txt is used.
    """
    override = os.environ.get("OUTPUT_PATH", "").strip()
    return Path(override) if override else Path(DEFAULT_OUTPUT)


def write_entry(path, text):
    """Write the validated line, creating parent folders as needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


def main(argv=None):
    """Validate the excuse, then write it to the resolved path."""
    try:
        line = validate(EXCUSE)
        write_entry(resolve_output_path(), line)
    except (OSError, ValueError) as error:
        print("error: %s" % error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
