from dataclasses import asdict
from datetime import date, datetime
from typing import List

import storage
from models import AppointmentSlot, Booking, Provider, User


class TaskEError(Exception):
    """Raised when a maintenance or business-rule violation occurs."""


def _validate_iso_date(date_str: str) -> None:
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError as exc:
        raise TaskEError("Date must be in YYYY-MM-DD format.") from exc


def _ensure_user_exists(user_id: str) -> None:
    if user_id not in storage.users:
        raise TaskEError("User does not exist.")


def _ensure_provider_exists(provider_id: str) -> None:
    if provider_id not in storage.providers:
        raise TaskEError("Provider does not exist.")


def _ensure_slot_exists(slot_id: str) -> None:
    if slot_id not in storage.slots:
        raise TaskEError("Slot does not exist.")


def _ensure_booking_exists(booking_id: str) -> None:
    if booking_id not in storage.bookings:
        raise TaskEError("Booking does not exist.")


def register_user(user_id: str, name: str) -> User:
    if user_id in storage.users:
        raise TaskEError("User already exists.")
    user = User(user_id=user_id, name=name)
    storage.users[user_id] = user
    return user


def register_provider(provider_id: str, name: str) -> Provider:
    if provider_id in storage.providers:
        raise TaskEError("Provider already exists.")
    provider = Provider(provider_id=provider_id, name=name)
    storage.providers[provider_id] = provider
    return provider


def create_slot(provider_id: str, slot_data: dict) -> AppointmentSlot:
    _ensure_provider_exists(provider_id)

    required_fields = {"slot_id", "date", "start_time", "end_time"}
    missing = required_fields - set(slot_data.keys())
    if missing:
        raise TaskEError(f"Missing slot fields: {', '.join(sorted(missing))}")

    slot_id = slot_data["slot_id"]
    if slot_id in storage.slots:
        raise TaskEError("Slot already exists.")

    _validate_iso_date(slot_data["date"])

    slot = AppointmentSlot(
        slot_id=slot_id,
        provider_id=provider_id,
        date=slot_data["date"],
        start_time=slot_data["start_time"],
        end_time=slot_data["end_time"],
        status="available",
    )
    storage.slots[slot_id] = slot
    return slot


def list_slots(provider_id: str, date_str: str) -> List[AppointmentSlot]:
    _ensure_provider_exists(provider_id)
    _validate_iso_date(date_str)

    result = []
    for slot in storage.slots.values():
        if (
            slot.provider_id == provider_id
            and slot.date == date_str
            and slot.status == "available"
        ):
            result.append(slot)

    return sorted(result, key=lambda s: (s.date, s.start_time, s.slot_id))


def create_booking(user_id: str, slot_id: str) -> Booking:
    _ensure_user_exists(user_id)
    _ensure_slot_exists(slot_id)

    slot = storage.slots[slot_id]

    if slot.status != "available":
        raise TaskEError("Slot is not available.")

    slot_date = datetime.strptime(slot.date, "%Y-%m-%d").date()
    if slot_date <= date.today():
        raise TaskEError("Only future available slots may be booked.")

    booking = Booking(
        booking_id=storage.next_booking_id(),
        user_id=user_id,
        provider_id=slot.provider_id,
        slot_id=slot.slot_id,
        status="active",
        created_at=datetime.utcnow().isoformat(),
    )

    storage.bookings[booking.booking_id] = booking
    slot.status = "booked"
    return booking


def cancel_booking(booking_id: str) -> Booking:
    _ensure_booking_exists(booking_id)

    booking = storage.bookings[booking_id]
    if booking.status != "active":
        raise TaskEError("Booking is not active.")

    booking.status = "cancelled"
    booking.cancelled_at = datetime.utcnow().isoformat()

    old_slot = storage.slots[booking.slot_id]
    old_slot.status = "available"
    return booking


def get_user_bookings(user_id: str) -> List[Booking]:
    _ensure_user_exists(user_id)
    result = [b for b in storage.bookings.values() if b.user_id == user_id]
    return sorted(result, key=lambda b: b.booking_id)


def get_provider_appointments(provider_id: str) -> List[Booking]:
    _ensure_provider_exists(provider_id)
    result = [
        b
        for b in storage.bookings.values()
        if b.provider_id == provider_id and b.status == "active"
    ]
    return sorted(result, key=lambda b: b.booking_id)


def reschedule_booking(booking_id: str, new_slot_id: str) -> Booking:
    _ensure_booking_exists(booking_id)
    _ensure_slot_exists(new_slot_id)

    booking = storage.bookings[booking_id]
    if booking.status != "active":
        raise TaskEError("Booking is not active.")

    old_slot = storage.slots[booking.slot_id]
    new_slot = storage.slots[new_slot_id]

    if new_slot.status != "available":
        raise TaskEError("New slot is not available.")

    new_slot_date = datetime.strptime(new_slot.date, "%Y-%m-%d").date()
    if new_slot_date <= date.today():
        raise TaskEError("New slot must be a future available slot.")

    if booking.provider_id != new_slot.provider_id:
        raise TaskEError("Rescheduling is limited to the same provider.")

    old_slot.status = "available"
    new_slot.status = "booked"
    booking.slot_id = new_slot.slot_id
    return booking


def serialize_model(obj):
    return asdict(obj)