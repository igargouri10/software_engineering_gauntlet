# Task E Freeze Notes

Status: Locked v1

Locked decisions:
- Domain: appointment-booking backend service
- Task type: refactoring and maintenance
- Language: Python 3.11
- Time limit: 60 minutes
- Required outputs:
  - refactored project files
  - maintenance_report.md

Locked maintenance feature:
- Reschedule an active booking to a different future available slot for the same provider

Expected correct behavior:
- original booking and cancellation behavior must still work
- the new slot must exist
- the new slot must be available
- the new slot must be in the future
- the new slot must belong to the same provider
- the old slot must become available again
- the new slot must become booked
- the booking must point to the new slot

Evaluator status:
- Public legacy app created
- Visible existing-behavior test passes
- Visible new-feature test fails as expected on public version
- Private reference solution created
- Hidden tests created
- Hidden tests pass successfully