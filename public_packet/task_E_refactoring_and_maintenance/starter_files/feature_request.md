# Feature Request

## Requested Feature
Add support for rescheduling an active booking to a different future available slot for the same provider.

## Expected Behavior
When a user reschedules an active booking:
1. the new slot must exist
2. the new slot must be available
3. the new slot must be in the future
4. the new slot must belong to the same provider as the original booking
5. the old slot must become available again
6. the new slot must become booked
7. the booking must now point to the new slot

## Notes
- Keep the feature scope limited to rescheduling within the same provider.
- Preserve the rest of the booking system behavior.
- The feature should integrate cleanly into the existing codebase.