"""JSON Cleanup Sprint — writes the judged Node.js program to entry.txt.

The entry text is a Node.js 22 program (standard library only) that reads a
JSON array of records from stdin, keeps the first record per id, sorts the
survivors by ascending numeric id, and writes them to stdout with every
field preserved. Deterministic; no input of its own.
"""

import os
from pathlib import Path

TEXT = """'use strict';
const fs = require('node:fs');

// Read the whole input: a JSON array of records (possibly empty).
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// Keep the first record for each id. A Map gives O(1) lookup, and a
// duplicate is never stored, so later copies cannot replace the first.
// Records are kept as parsed, so every field survives untouched.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort survivors by ascending numeric id (negatives included). The
// comparison form stays exact at the safe-integer extremes, where
// subtracting two ids could round. Overall: O(n log n), one pass to dedupe.
const cleaned = [...firstById.values()]
  .sort((a, b) => (a.id > b.id) - (a.id < b.id));

process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
