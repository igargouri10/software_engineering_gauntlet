# Bug Scenario

## Reported Problem
The appointment-booking system appears to handle booking cancellation incorrectly.

A cancelled booking should make the corresponding appointment slot available again for future booking. However, the observed behavior does not match this expected rule.

## Your Task
Investigate the provided codebase, identify the root cause of the issue, and implement a fix.

## Expected Behavior
When an active booking is cancelled:
1. the booking status should become cancelled
2. the corresponding slot should become available again
3. the slot should be bookable again if it is still in the future

## Notes
- The issue is expected to be caused by a defect in the provided implementation.
- You should identify the root cause, not just describe the symptom.
- Preserve the existing project structure.