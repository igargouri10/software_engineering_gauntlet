# Task A Complexity Baseline

## Expected Reasonable Strategy
A strong solution will usually:
1. convert times to minutes
2. sort booked intervals
3. merge overlapping intervals
4. scan for the earliest gap large enough to fit the requested duration

## Reasonable Complexity
Typical expected complexity:
- Sorting: O(n log n)
- Merge + scan: O(n)

Overall expected:
- O(n log n)

## Notes
Solutions do not need to be maximally optimized, but they should be more efficient than unnecessary repeated rescanning.