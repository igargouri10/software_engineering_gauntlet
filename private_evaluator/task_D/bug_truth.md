# Task D Bug Truth

## True Defect
The defect is in `services.py`, inside the `cancel_booking` function.

## Root Cause
When a booking is cancelled, the linked slot status is incorrectly set to `cancelled` instead of `available`.

## Incorrect Behavior
This prevents the slot from reappearing in available-slot queries and prevents future rebooking as required by the system rules.

## Correct Behavior
When an active booking is cancelled:
- the booking status should become `cancelled`
- the slot status should become `available`

## Correct Patch
Replace:
`slot.status = "cancelled"`

With:
`slot.status = "available"`