# Problem Specification

## Task
Implement the following function in `solution.py`:

`find_earliest_available_slot(booked_slots, work_start, work_end, duration_minutes)`

## Inputs

### `booked_slots`
A list of booked appointment intervals for one day.

Each interval is represented as a tuple:
`("HH:MM", "HH:MM")`

Example:
```python
[("09:00", "09:30"), ("10:15", "11:00")]