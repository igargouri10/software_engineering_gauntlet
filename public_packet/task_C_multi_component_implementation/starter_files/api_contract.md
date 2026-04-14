# API Contract

## Required Endpoints

### Provider Slots
- `POST /providers/{provider_id}/slots`
  - Create an appointment slot
- `GET /providers/{provider_id}/slots?date=YYYY-MM-DD`
  - List slots for a provider on a given date

### Bookings
- `POST /bookings`
  - Create a booking for a slot
- `DELETE /bookings/{booking_id}`
  - Cancel a booking

### Queries
- `GET /users/{user_id}/bookings`
  - Return booking history for a user
- `GET /providers/{provider_id}/appointments`
  - Return scheduled appointments for a provider

## Minimum Behavior Rules
- A slot cannot be booked twice.
- A cancelled booking reopens the slot.
- Only future available slots may be booked.
- Requests should return structured JSON responses.