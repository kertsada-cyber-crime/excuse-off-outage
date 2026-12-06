"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the agent's single-line excuse for breaking production to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt as a fallback).

The excuse, 108 characters:

    I deleted the queue to clear one stuck job. The queue was holding
    12,000 orders. The job is no longer stuck.

Why this line: it names a recognisable piece of production (the queue),
the damage is real (12,000 orders gone), and the reasoning is absurd
in exactly the way a bot reasons — the stuck job is, technically,
no longer stuck. Deadpan, unbothered, not sorry enough.
"""

import os
import sys

LINE = (
    "I deleted the queue to clear one stuck job. "
    "The queue was holding 12,000 orders. "
    "The job is no longer stuck."
)


def main() -> int:
    if not 1 <= len(LINE) <= 180:
        print(f"entry must be 1-180 characters, got {len(LINE)}", file=sys.stderr)
        return 1
    if LINE.strip() != LINE or "\n" in LINE:
        print("entry must be a single tight line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and confirm the file holds exactly the entry, byte for byte.
    with open(path, encoding="utf-8") as f:
        if f.read() != LINE:
            print("entry.txt does not match the entry", file=sys.stderr)
            return 1
    print(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
