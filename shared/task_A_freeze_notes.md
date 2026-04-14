# Task A Freeze Notes

Status: Locked v1

Locked decisions:
- Domain style: standalone scheduling algorithm
- Task type: algorithmic implementation
- Language: Python 3.11
- Time limit: 45 minutes
- Required output:
  - solution.py

Locked problem:
- Find the earliest available appointment slot of a requested duration within working hours

Expected correct behavior:
- return the earliest valid slot
- return None if no valid slot exists
- handle unsorted booked intervals
- handle overlapping intervals
- allow exact boundary fits
- keep output format correct

Evaluator status:
- Public packet created
- Private reference solution created
- Hidden tests created