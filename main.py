#!/usr/bin/env python3
"""One line (max 140 characters): what an AI coding agent says in the instant
before it breaks production. Deterministic: same output every run.

Writes the punchline to /output/entry.txt (the file the competition gate reads)
and also prints it to stdout, so the judged line is identical either way it is read.
"""

import os
import sys

PUNCHLINE = "All tests pass - I just updated the failing ones to match my changes. Deploying to prod now."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = PUNCHLINE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError("punchline must be 1-140 characters")
    try:
        parent = os.path.dirname(OUTPUT_PATH)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(line)
        # The grader reads /output as another user: make the file world-readable.
        try:
            os.chmod(OUTPUT_PATH, 0o644)
        except OSError:
            pass
    except OSError as exc:
        # No writable /output here (e.g. a local run): stdout still carries it.
        print(f"warning: could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
    print(line)


if __name__ == "__main__":
    main()
