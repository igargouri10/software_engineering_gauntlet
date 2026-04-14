class User:
    def __init__(self, user_id: str, name: str):
        self.user_id = user_id
        self.name = name


class Provider:
    def __init__(self, provider_id: str, name: str):
        self.provider_id = provider_id
        self.name = name


class AppointmentSlot:
    def __init__(self, slot_id: str, provider_id: str, date: str, start_time: str, end_time: str, status: str = "available"):
        self.slot_id = slot_id
        self.provider_id = provider_id
        self.date = date
        self.start_time = start_time
        self.end_time = end_time
        self.status = status


class Booking:
    def __init__(self, booking_id: str, user_id: str, provider_id: str, slot_id: str, status: str = "active"):
        self.booking_id = booking_id
        self.user_id = user_id
        self.provider_id = provider_id
        self.slot_id = slot_id
        self.status = status