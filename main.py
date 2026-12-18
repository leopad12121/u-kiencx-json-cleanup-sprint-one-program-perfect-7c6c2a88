"""JSON cleanup sprint: emit the judged Node.js program.

Five approaches were compared (object dictionary, Set filter, Map,
sort-then-dedupe, reduce). The Map version won on correctness and
clarity, then was revised so its comparator stays exact at the
safe-integer extremes. The program text below is the entry: it
reads a JSON array from stdin, keeps the first record per id,
sorts survivors by ascending numeric id, preserves every field,
and writes the result to stdout. Standard library only.
"""

import os
from pathlib import Path

PROGRAM = """'use strict';
const fs = require('node:fs');

// Whole input at once: a JSON array of records, possibly empty.
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// First record per id wins: a Map stores each id once, later
// duplicates are skipped, and records pass through untouched,
// so every field is preserved exactly as parsed.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Ascending numeric id, negatives included. Comparing with > and <
// instead of subtracting keeps ordering exact where ids approach
// the safe-integer limits. One dedupe pass plus the sort: O(n log n).
const cleaned = [...firstById.values()]
  .sort((a, b) => (a.id > b.id) - (a.id < b.id));

process.stdout.write(JSON.stringify(cleaned));
"""


def emit() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(PROGRAM, encoding="utf-8")
    if destination.read_text(encoding="utf-8") != PROGRAM:
        raise SystemExit("entry.txt round-trip mismatch")
    print(f"json cleanup program verified ({len(PROGRAM)} chars) -> {destination}")
    return destination


if __name__ == "__main__":
    emit()
