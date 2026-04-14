# Appointment Booking Service - Implementation Requirements

## Overview
Implement a small backend service for scheduling appointments between users and service providers.

## Required Functional Features
1. Providers can create appointment slots.
2. Users can view available slots by provider and date.
3. Users can book an available slot.
4. Users can cancel an existing booking.
5. Providers can view their scheduled appointments.
6. Users can view their booking history.
7. The system must prevent double-booking of the same slot.
8. A cancelled booking must make the slot available again.
9. Users may only book future available slots.

## Required Components
Your implementation must include the following logical parts:
1. Data models
2. Storage layer
3. Business logic / service layer
4. API layer

## Simplifying Assumptions
1. Full authentication is not required.
2. Time zones may be ignored.
3. Data may be stored in memory.
4. Notifications and payments are out of scope.

## Out of Scope
1. Frontend development
2. Production deployment
3. Third-party integrations
4. Database persistence beyond the provided scope