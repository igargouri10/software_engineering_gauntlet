import os
import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
APP_DIR = CURRENT_DIR.parent / "reference_solution" / "app"
sys.path.insert(0, str(APP_DIR))

import storage
from services import (
    cancel_booking,
    create_booking,
    create_slot,
    get_provider_appointments,
    get_user_bookings,
    register_provider,
    register_user,
    reschedule_booking,
    TaskEError,
)


class TaskEHiddenTests(unittest.TestCase):
    def setUp(self):
        storage.reset_storage()
        register_user("user_1", "Alice")
        register_user("user_2", "Bob")
        register_provider("provider_1", "Dr. Bob")
        register_provider("provider_2", "Dr. Eve")

    def _future_date(self, days=2):
        return (date.today() + timedelta(days=days)).isoformat()

    def _past_date(self, days=2):
        return (date.today() - timedelta(days=days)).isoformat()

    def test_existing_cancellation_behavior_still_works(self):
        future_date = self._future_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_a",
                "date": future_date,
                "start_time": "10:00",
                "end_time": "10:30",
            },
        )

        booking = create_booking("user_1", "slot_a")
        cancel_booking(booking.booking_id)

        self.assertEqual(storage.slots["slot_a"].status, "available")
        self.assertEqual(storage.bookings[booking.booking_id].status, "cancelled")

    def test_reschedule_moves_booking_to_new_slot(self):
        future_date = self._future_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_old",
                "date": future_date,
                "start_time": "10:00",
                "end_time": "10:30",
            },
        )

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_new",
                "date": future_date,
                "start_time": "11:00",
                "end_time": "11:30",
            },
        )

        booking = create_booking("user_1", "slot_old")
        updated = reschedule_booking(booking.booking_id, "slot_new")

        self.assertEqual(updated.slot_id, "slot_new")
        self.assertEqual(storage.slots["slot_old"].status, "available")
        self.assertEqual(storage.slots["slot_new"].status, "booked")

    def test_reschedule_requires_same_provider(self):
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

        create_slot(
            "provider_2",
            {
                "slot_id": "slot_2",
                "date": future_date,
                "start_time": "11:00",
                "end_time": "11:30",
            },
        )

        booking = create_booking("user_1", "slot_1")

        with self.assertRaises(TaskEError):
            reschedule_booking(booking.booking_id, "slot_2")

    def test_reschedule_requires_active_booking(self):
        future_date = self._future_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_x",
                "date": future_date,
                "start_time": "09:00",
                "end_time": "09:30",
            },
        )

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_y",
                "date": future_date,
                "start_time": "09:30",
                "end_time": "10:00",
            },
        )

        booking = create_booking("user_1", "slot_x")
        cancel_booking(booking.booking_id)

        with self.assertRaises(TaskEError):
            reschedule_booking(booking.booking_id, "slot_y")

    def test_reschedule_requires_future_available_slot(self):
        future_date = self._future_date()
        past_date = self._past_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_live",
                "date": future_date,
                "start_time": "10:00",
                "end_time": "10:30",
            },
        )

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_past",
                "date": past_date,
                "start_time": "11:00",
                "end_time": "11:30",
            },
        )

        booking = create_booking("user_1", "slot_live")

        with self.assertRaises(TaskEError):
            reschedule_booking(booking.booking_id, "slot_past")

    def test_user_history_and_provider_schedule_remain_consistent(self):
        future_date = self._future_date()

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_one",
                "date": future_date,
                "start_time": "10:00",
                "end_time": "10:30",
            },
        )

        create_slot(
            "provider_1",
            {
                "slot_id": "slot_two",
                "date": future_date,
                "start_time": "11:00",
                "end_time": "11:30",
            },
        )

        booking = create_booking("user_1", "slot_one")
        reschedule_booking(booking.booking_id, "slot_two")

        user_bookings = get_user_bookings("user_1")
        provider_bookings = get_provider_appointments("provider_1")

        self.assertEqual(len(user_bookings), 1)
        self.assertEqual(len(provider_bookings), 1)
        self.assertEqual(user_bookings[0].slot_id, "slot_two")
        self.assertEqual(provider_bookings[0].slot_id, "slot_two")


if __name__ == "__main__":
    unittest.main()