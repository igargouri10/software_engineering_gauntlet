# Design Document

## 1. Problem Summary
The system is a backend service for scheduling appointments between users and service providers. Users must be able to register, browse provider availability, book appointment slots, cancel bookings, and review their booking history. Providers must be able to define available slots and view their scheduled appointments. The system must prevent double-booking and should be designed in a modular way that supports future growth.

## 2. Component Decomposition

### 2.1 API Layer
The API Layer exposes the main endpoints used by clients. It accepts requests, validates request structure at a basic level, forwards requests to the appropriate service, and returns structured responses.

### 2.2 Authentication Service
This component manages user and provider login and basic identity handling at a high level. Since full security is out of scope, this service is described conceptually rather than in implementation detail.

### 2.3 Provider Availability Service
This service allows providers to create and manage available appointment slots. It is responsible for storing and retrieving available slots and ensuring that availability records are well-formed.

### 2.4 Booking Service
This is the core business-logic component. It handles booking creation, validates that a slot is still available, prevents double-booking, and processes cancellations.

### 2.5 Appointment Query Service
This component supports read-oriented operations such as viewing booking history for users and viewing scheduled appointments for providers.

### 2.6 Data Access Layer
This layer abstracts the database from the business services. It is responsible for reading and writing entities such as users, providers, slots, and bookings.

## 3. Database Schema

### 3.1 Main Entities

#### User
Represents a person booking appointments.
- user_id
- name
- email
- password_hash or auth_reference

#### Provider
Represents a service provider offering appointment slots.
- provider_id
- name
- specialty or service_type
- email
- password_hash or auth_reference

#### AppointmentSlot
Represents a provider-defined time slot that may be booked.
- slot_id
- provider_id
- start_time
- end_time
- status

Possible status values:
- available
- booked
- cancelled or inactive

#### Booking
Represents a user’s reservation of a specific slot.
- booking_id
- user_id
- provider_id
- slot_id
- booking_status
- created_at
- cancelled_at

Possible booking_status values:
- active
- cancelled

### 3.2 Relationships
- One provider can define many appointment slots.
- One user can create many bookings.
- One appointment slot belongs to one provider.
- One booking belongs to one user, one provider, and one slot.
- One slot can have at most one active booking.

## 4. API Endpoints

### Authentication
- `POST /users/register`  
  Create a new user account.

- `POST /providers/register`  
  Create a new provider account.

- `POST /auth/login`  
  Log in as a user or provider.

### Provider Availability
- `POST /providers/{provider_id}/slots`  
  Create an available appointment slot.

- `GET /providers/{provider_id}/slots?date=YYYY-MM-DD`  
  View a provider’s slots for a given date.

### Booking
- `POST /bookings`  
  Create a booking for a selected slot.

- `DELETE /bookings/{booking_id}`  
  Cancel an existing booking.

### Query Endpoints
- `GET /users/{user_id}/bookings`  
  View a user’s booking history.

- `GET /providers/{provider_id}/appointments`  
  View a provider’s scheduled appointments.

## 5. Data Flow Description

### 5.1 Booking Flow
1. The user requests available slots for a selected provider and date.
2. The API Layer forwards the request to the Provider Availability Service or Appointment Query Service.
3. The system returns slots currently marked as available.
4. The user submits a booking request for a chosen slot.
5. The Booking Service checks whether the slot still exists, is in the future, and is still available.
6. If valid, the Booking Service creates a booking record and updates the slot status to booked.
7. The system returns a successful booking response.

### 5.2 Cancellation Flow
1. The user sends a cancellation request for an existing booking.
2. The API Layer forwards the request to the Booking Service.
3. The Booking Service verifies that the booking exists and is currently active.
4. The booking status is updated to cancelled.
5. The linked slot is made available again.
6. The system returns a confirmation response.

## 6. Design Rationale
The design separates request handling, business logic, and data access to improve clarity and maintainability. The Booking Service is isolated because booking rules are central to correctness, especially prevention of double-booking. The Provider Availability Service is separated from booking to keep provider scheduling concerns distinct from user reservation logic. The Data Access Layer is abstracted so the business services do not directly depend on storage details. This structure makes the design easier to extend and easier for a team to maintain.

## 7. Scalability and Maintainability Notes
The design supports future growth by separating major responsibilities into distinct components. This makes it easier to expand the system later with features such as reminders, payment support, role-based access, or reporting. The API Layer can grow without tightly coupling clients to storage details. The service decomposition also helps testing because booking logic, availability logic, and query logic can be validated independently. If the system grows significantly, some services could later be split further, but the current design is appropriate for a small-to-medium backend system.