## Interval membership & range-based classification

### Problem type

This belongs to the family of interval-containment / range-membership problems. You are
given a set of numeric ranges and a list of values. The task is to determine whether each
value falls inside any of those ranges.

These problems commonly appear when classifying or validating numbers based on numeric
boundaries.

### What to consider

- Inclusive bounds: a range like `3-5` means `3 ≤ x ≤ 5`.
- Overlapping ranges: intervals can overlap or nest; a value is valid if it fits in any of them.
- Efficiency: brute-force checking is usually fine for Advent of Code inputs, but merging
  intervals and using binary search can be useful for larger data.

Edge cases:

- Single-element ranges (e.g. `7-7`).
- Fully nested ranges (e.g. `10-20` and `12-18`).
- Gaps between ranges where values should be rejected.

### Data representation

- Convert ranges like `"3-5"` into tuples `(3, 5)`.
- Store ranges in a list and available IDs in another list.

Example:

```py
ranges = [(3, 5), (10, 14), (16, 20), (12, 18)]
values = [1, 5, 8, 11, 17, 32]
```

### Common patterns & algorithms

1. Simple membership check (brute force)

This is straightforward and often enough for AoC:

```py
fresh_count = 0
for value in values:
	for start, end in ranges:
		if start <= value <= end:
			fresh_count += 1
			break
```

2. Merging overlapping intervals

To reduce checks and improve performance:

- Sort ranges by start.
- Merge overlapping or touching intervals.

Example: `10-14` and `12-18` → merged into `10-18`.

3. Binary search for membership

After merging, you can perform O(log n) lookups by using binary search over the
merged interval list instead of O(n) scanning.

4. Related concepts

- Interval scheduling
- Categorization by thresholds
- Timeline / segment classification
- IP range checks
- Segment/interval trees (usually overkill for AoC)

### General strategy template

1. Parse ranges into `(start, end)` tuples.
2. Optionally merge overlapping ranges.
3. Count values that fall into any interval.

```py
def is_inside_any(value, ranges):
	for start, end in ranges:
		if start <= value <= end:
			return True
	return False

fresh_count = sum(1 for v in values if is_inside_any(v, ranges))
```

### Next steps

- If you want, I can generate a reusable template file `notes_day5.md`.
- I can also add ready-to-use merging and membership helper functions and unit tests.
