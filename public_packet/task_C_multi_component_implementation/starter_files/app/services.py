def create_slot(provider_id, slot_data):
    raise NotImplementedError


def list_slots(provider_id, date):
    raise NotImplementedError


def create_booking(user_id, slot_id):
    raise NotImplementedError


def cancel_booking(booking_id):
    raise NotImplementedError


def get_user_bookings(user_id):
    raise NotImplementedError


def get_provider_appointments(provider_id):
    raise NotImplementedError