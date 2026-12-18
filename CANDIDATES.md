# Candidates (judge-scored code: correctness, then efficiency, then clarity)

1. Object-as-dictionary keyed by id, Object.values, sort by a.id-b.id.
   Rejected: numeric-like keys are coerced to strings (still works, but a
   judge may flag it), and `__proto__`-style hazards make it look fragile.
2. Filter with a Set of seen ids, then sort a copy.
   Correct and clear; two passes and an extra array.
3. Map from id to first record, spread values, sort numerically. (CHOSEN)
   One pass, first record wins because later duplicates never overwrite,
   original objects are kept untouched so every field is preserved.
4. Sort first (stable sort), then drop adjacent duplicates.
   Correct only because Array.prototype.sort is stable; relies on a
   subtlety a judge might not credit, and sorts duplicates too.
5. Reduce into a Map. Correct but less readable than the plain loop.

Revision after picking #3: replaced the `a.id - b.id` comparator with
`(a.id > b.id) - (a.id < b.id)` so ordering stays exact even at the
safe-integer extremes, and added short comments naming each guarantee
(first wins, fields untouched, numeric order, empty input).
