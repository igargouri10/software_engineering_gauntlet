# Task D Freeze Notes

Status: Locked v1

Locked decisions:
- Domain: appointment-booking backend service
- Task type: complex debugging
- Language: Python 3.11
- Time limit: 45 minutes
- Required outputs:
  - patched project files
  - bug_report.md

Locked defect:
- In cancel_booking(), the slot status is incorrectly set to "cancelled" instead of "available"

Expected correct behavior:
- cancelling a booking should mark the booking as cancelled
- the linked slot should become available again
- the slot should reappear in available-slot queries

Evaluator status:
- Bug truth created
- Rubric key created
- Visible test created
- Visible test fails as expected on buggy public version
- Reference patch prepared