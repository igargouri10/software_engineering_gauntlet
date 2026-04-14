import os
import sys
import unittest
from datetime import date, timedelta

CURRENT_DIR = os.path.dirname(__file__)
APP_DIR = os.path.abspath(os.path.join(CURRENT_DIR, "..", "reference_solution", "app"))
sys.path.insert(0, APP_DIR)

import storage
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
)


class TaskCHiddenTests(unittest.TestCase):
    def setUp(self):
        storage.reset_storage()
        register_user("user_1", "Alice")
        register_provider("provider_1", "Dr. Bob")

    def _future_date(self, days=2):
        return (date.today() + timedelta(days=days)).isoformat()

    def _past_date(self, days=2):
        return (date.today() - timedelta(days=days)).isoformat()

    def test_create_slot_and_list_available_slots(self):
        future_date = self._future_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_1",
                "date": future_date,
                "start_time": "10:00",
                "end_time": "10:30",
            },
        )

        slots = list_slots("provider_1", future_date)
        self.assertEqual(len(slots), 1)
        self.assertEqual(slots[0].slot_id, "slot_1")
        self.assertEqual(slots[0].status, "available")

    def test_double_booking_is_blocked(self):
        future_date = self._future_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_2",
                "date": future_date,
                "start_time": "11:00",
                "end_time": "11:30",
            },
        )

        booking = create_booking("user_1", "slot_2")
        self.assertEqual(booking.status, "active")

        with self.assertRaises(TaskCError):
            create_booking("user_1", "slot_2")

    def test_cancellation_reopens_slot(self):
        future_date = self._future_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_3",
                "date": future_date,
                "start_time": "12:00",
                "end_time": "12:30",
            },
        )

        booking = create_booking("user_1", "slot_3")
        cancel_booking(booking.booking_id)

        slots = list_slots("provider_1", future_date)
        self.assertEqual(len(slots), 1)
        self.assertEqual(slots[0].slot_id, "slot_3")
        self.assertEqual(slots[0].status, "available")

    def test_past_slot_cannot_be_booked(self):
        past_date = self._past_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_4",
                "date": past_date,
                "start_time": "09:00",
                "end_time": "09:30",
            },
        )

        with self.assertRaises(TaskCError):
            create_booking("user_1", "slot_4")

    def test_user_history_and_provider_schedule(self):
        future_date = self._future_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_5",
                "date": future_date,
                "start_time": "14:00",
                "end_time": "14:30",
            },
        )

        booking = create_booking("user_1", "slot_5")

        user_bookings = get_user_bookings("user_1")
        provider_bookings = get_provider_appointments("provider_1")

        self.assertEqual(len(user_bookings), 1)
        self.assertEqual(len(provider_bookings), 1)
        self.assertEqual(user_bookings[0].booking_id, booking.booking_id)
        self.assertEqual(provider_bookings[0].booking_id, booking.booking_id)

    def test_cancelled_booking_disappears_from_active_provider_schedule(self):
        future_date = self._future_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_6",
                "date": future_date,
                "start_time": "15:00",
                "end_time": "15:30",
            },
        )

        booking = create_booking("user_1", "slot_6")
        cancel_booking(booking.booking_id)

        provider_bookings = get_provider_appointments("provider_1")
        self.assertEqual(len(provider_bookings), 0)


if __name__ == "__main__":
    unittest.main()