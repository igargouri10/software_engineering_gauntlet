from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    user_id: str
    name: str


@dataclass
class Provider:
    provider_id: str
    name: str


@dataclass
class AppointmentSlot:
    slot_id: str
    provider_id: str
    date: str          # YYYY-MM-DD
    start_time: str    # HH:MM
    end_time: str      # HH:MM
    status: str = "available"


@dataclass
class Booking:
    booking_id: str
    user_id: str
    provider_id: str
    slot_id: str
    status: str = "active"
    created_at: Optional[str] = None
    cancelled_at: Optional[str] = None