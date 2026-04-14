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
    cancel_booking,
    create_booking,
    create_slot,
    list_slots,
    register_provider,
    register_user,
)


class ExistingBehaviorVisibleTests(unittest.TestCase):
    def setUp(self):
        storage.reset_storage()
        register_user("user_1", "Alice")
        register_provider("provider_1", "Dr. Bob")

    def _future_date(self, days=2):
        return (date.today() + timedelta(days=days)).isoformat()

    def test_cancelled_booking_reopens_slot(self):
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

        booking = create_booking("user_1", "slot_1")
        cancel_booking(booking.booking_id)

        slots = list_slots("provider_1", future_date)
        self.assertEqual(len(slots), 1)
        self.assertEqual(slots[0].slot_id, "slot_1")
        self.assertEqual(slots[0].status, "available")


if __name__ == "__main__":
    unittest.main()