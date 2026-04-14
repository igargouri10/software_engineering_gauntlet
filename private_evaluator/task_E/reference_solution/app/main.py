from services import (
    TaskEError,
    cancel_booking,
    create_booking,
    create_slot,
    get_provider_appointments,
    get_user_bookings,
    list_slots,
    register_provider,
    register_user,
    reschedule_booking,
    serialize_model,
)


def ok(data):
    return {"status_code": 200, "data": data}


def made(data):
    return {"status_code": 201, "data": data}


def bad(message):
    return {"status_code": 400, "error": message}


def post_user_register(user_id: str, name: str):
    try:
        x = register_user(user_id, name)
        return made(serialize_model(x))
    except TaskEError as exc:
        return bad(str(exc))


def post_provider_register(provider_id: str, name: str):
    try:
        x = register_provider(provider_id, name)
        return made(serialize_model(x))
    except TaskEError as exc:
        return bad(str(exc))


def post_provider_slot(provider_id: str, payload: dict):
    try:
        x = create_slot(provider_id, payload)
        return made(serialize_model(x))
    except TaskEError as exc:
        return bad(str(exc))


def get_provider_slots(provider_id: str, date_str: str):
    try:
        xs = list_slots(provider_id, date_str)
        return ok([serialize_model(item) for item in xs])
    except TaskEError as exc:
        return bad(str(exc))


def post_booking(user_id: str, slot_id: str):
    try:
        x = create_booking(user_id, slot_id)
        return made(serialize_model(x))
    except TaskEError as exc:
        return bad(str(exc))


def delete_booking(booking_id: str):
    try:
        x = cancel_booking(booking_id)
        return ok(serialize_model(x))
    except TaskEError as exc:
        return bad(str(exc))


def get_user_booking_history(user_id: str):
    try:
        xs = get_user_bookings(user_id)
        return ok([serialize_model(item) for item in xs])
    except TaskEError as exc:
        return bad(str(exc))


def get_provider_schedule(provider_id: str):
    try:
        xs = get_provider_appointments(provider_id)
        return ok([serialize_model(item) for item in xs])
    except TaskEError as exc:
        return bad(str(exc))


def post_reschedule_booking(booking_id: str, new_slot_id: str):
    try:
        x = reschedule_booking(booking_id, new_slot_id)
        return ok(serialize_model(x))
    except TaskEError as exc:
        return bad(str(exc))