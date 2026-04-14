from services import (
    TaskCError,
    cancel_booking,
    create_booking,
    create_slot,
    get_provider_appointments,
    get_user_bookings,
    list_slots,
    register_provider,
    register_user,
    serialize_model,
)


def response_ok(data):
    return {"status_code": 200, "data": data}


def response_created(data):
    return {"status_code": 201, "data": data}


def response_error(message, status_code=400):
    return {"status_code": status_code, "error": message}


def post_user_register(user_id: str, name: str):
    try:
        user = register_user(user_id, name)
        return response_created(serialize_model(user))
    except TaskCError as exc:
        return response_error(str(exc))


def post_provider_register(provider_id: str, name: str):
    try:
        provider = register_provider(provider_id, name)
        return response_created(serialize_model(provider))
    except TaskCError as exc:
        return response_error(str(exc))


def post_provider_slot(provider_id: str, payload: dict):
    try:
        slot = create_slot(provider_id, payload)
        return response_created(serialize_model(slot))
    except TaskCError as exc:
        return response_error(str(exc))


def get_provider_slots(provider_id: str, date_str: str):
    try:
        slots = list_slots(provider_id, date_str)
        return response_ok([serialize_model(slot) for slot in slots])
    except TaskCError as exc:
        return response_error(str(exc))


def post_booking(user_id: str, slot_id: str):
    try:
        booking = create_booking(user_id, slot_id)
        return response_created(serialize_model(booking))
    except TaskCError as exc:
        return response_error(str(exc))


def delete_booking(booking_id: str):
    try:
        booking = cancel_booking(booking_id)
        return response_ok(serialize_model(booking))
    except TaskCError as exc:
        return response_error(str(exc))


def get_user_booking_history(user_id: str):
    try:
        bookings = get_user_bookings(user_id)
        return response_ok([serialize_model(b) for b in bookings])
    except TaskCError as exc:
        return response_error(str(exc))


def get_provider_schedule(provider_id: str):
    try:
        bookings = get_provider_appointments(provider_id)
        return response_ok([serialize_model(b) for b in bookings])
    except TaskCError as exc:
        return response_error(str(exc))