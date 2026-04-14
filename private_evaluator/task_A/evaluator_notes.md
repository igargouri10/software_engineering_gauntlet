# Task A Evaluator Notes

A strong answer should:
- correctly parse and compare times
- sort intervals if needed
- merge overlapping intervals correctly
- find the earliest valid gap
- return None when no valid slot exists
- preserve the required output format

A weak answer usually:
- assumes intervals are already sorted
- fails on overlapping bookings
- mishandles exact boundary fits
- returns the wrong format
- ignores the no-solution case