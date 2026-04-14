users = {}
providers = {}
slots = {}
bookings = {}

_booking_counter = 0


def next_booking_id() -> str:
    global _booking_counter
    _booking_counter += 1
    return f"booking_{_booking_counter}"


def reset_storage() -> None:
    global _booking_counter
    users.clear()
    providers.clear()
    slots.clear()
    bookings.clear()
    _booking_counter = 0