import os
import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
APP_DIR = CURRENT_DIR.parent / "legacy_app"
sys.path.insert(0, str(APP_DIR))

import storage
from services import (
    create_booking,
    create_slot,
    register_provider,
    register_user,
    reschedule_booking,
)


class RescheduleFeatureVisibleTests(unittest.TestCase):
    def setUp(self):
        storage.reset_storage()
        register_user("user_1", "Alice")
        register_provider("provider_1", "Dr. Bob")

    def _future_date(self, days=2):
        return (date.today() + timedelta(days=days)).isoformat()

    def test_reschedule_moves_booking_and_updates_slots(self):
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


if __name__ == "__main__":
    unittest.main()