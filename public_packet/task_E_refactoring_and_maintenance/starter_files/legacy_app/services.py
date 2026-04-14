from dataclasses import asdict
from datetime import date, datetime

import storage
from models import AppointmentSlot, Booking, Provider, User


class TaskEError(Exception):
    pass


def register_user(user_id: str, name: str):
    if user_id in storage.users:
        raise TaskEError("User already exists.")
    u = User(user_id=user_id, name=name)
    storage.users[user_id] = u
    return u


def register_provider(provider_id: str, name: str):
    if provider_id in storage.providers:
        raise TaskEError("Provider already exists.")
    p = Provider(provider_id=provider_id, name=name)
    storage.providers[provider_id] = p
    return p


def create_slot(provider_id: str, slot_data: dict):
    if provider_id not in storage.providers:
        raise TaskEError("Provider does not exist.")
    if "slot_id" not in slot_data:
        raise TaskEError("Missing slot_id")
    if "date" not in slot_data:
        raise TaskEError("Missing date")
    if "start_time" not in slot_data:
        raise TaskEError("Missing start_time")
    if "end_time" not in slot_data:
        raise TaskEError("Missing end_time")
    if slot_data["slot_id"] in storage.slots:
        raise TaskEError("Slot already exists.")
    try:
        datetime.strptime(slot_data["date"], "%Y-%m-%d")
    except ValueError as exc:
        raise TaskEError("Date must be in YYYY-MM-DD format.") from exc

    x = AppointmentSlot(
        slot_id=slot_data["slot_id"],
        provider_id=provider_id,
        date=slot_data["date"],
        start_time=slot_data["start_time"],
        end_time=slot_data["end_time"],
        status="available",
    )
    storage.slots[x.slot_id] = x
    return x


def list_slots(provider_id: str, date_str: str):
    if provider_id not in storage.providers:
        raise TaskEError("Provider does not exist.")
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError as exc:
        raise TaskEError("Date must be in YYYY-MM-DD format.") from exc

    out = []
    for x in storage.slots.values():
        if x.provider_id == provider_id and x.date == date_str and x.status == "available":
            out.append(x)
    return sorted(out, key=lambda s: (s.date, s.start_time, s.slot_id))


def create_booking(user_id: str, slot_id: str):
    if user_id not in storage.users:
        raise TaskEError("User does not exist.")
    if slot_id not in storage.slots:
        raise TaskEError("Slot does not exist.")

    slot = storage.slots[slot_id]

    if slot.status != "available":
        raise TaskEError("Slot is not available.")

    slot_date = datetime.strptime(slot.date, "%Y-%m-%d").date()
    if slot_date <= date.today():
        raise TaskEError("Only future available slots may be booked.")

    b = Booking(
        booking_id=storage.next_booking_id(),
        user_id=user_id,
        provider_id=slot.provider_id,
        slot_id=slot.slot_id,
        status="active",
        created_at=datetime.utcnow().isoformat(),
    )
    storage.bookings[b.booking_id] = b
    slot.status = "booked"
    return b


def cancel_booking(booking_id: str):
    if booking_id not in storage.bookings:
        raise TaskEError("Booking does not exist.")
    b = storage.bookings[booking_id]
    if b.status != "active":
        raise TaskEError("Booking is not active.")
    b.status = "cancelled"
    b.cancelled_at = datetime.utcnow().isoformat()
    old_slot = storage.slots[b.slot_id]
    old_slot.status = "available"
    return b


def get_user_bookings(user_id: str):
    if user_id not in storage.users:
        raise TaskEError("User does not exist.")
    out = []
    for b in storage.bookings.values():
        if b.user_id == user_id:
            out.append(b)
    return sorted(out, key=lambda x: x.booking_id)


def get_provider_appointments(provider_id: str):
    if provider_id not in storage.providers:
        raise TaskEError("Provider does not exist.")
    out = []
    for b in storage.bookings.values():
        if b.provider_id == provider_id and b.status == "active":
            out.append(b)
    return sorted(out, key=lambda x: x.booking_id)


def reschedule_booking(booking_id: str, new_slot_id: str):
    raise TaskEError("Reschedule feature is not implemented yet.")


def serialize_model(obj):
    return asdict(obj)