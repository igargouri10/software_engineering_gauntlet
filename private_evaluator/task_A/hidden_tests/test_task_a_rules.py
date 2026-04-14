import os
import sys
import unittest
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
APP_DIR = CURRENT_DIR.parent / "reference_solution"
sys.path.insert(0, str(APP_DIR))

from solution import find_earliest_available_slot


class TaskAHiddenTests(unittest.TestCase):
    def test_empty_bookings(self):
        result = find_earliest_available_slot([], "09:00", "10:00", 30)
        self.assertEqual(result, ("09:00", "09:30"))

    def test_unsorted_intervals(self):
        result = find_earliest_available_slot(
            [("10:30", "11:00"), ("09:30", "10:00")],
            "09:00",
            "12:00",
            30,
        )
        self.assertEqual(result, ("09:00", "09:30"))

    def test_overlapping_intervals(self):
        result = find_earliest_available_slot(
            [("09:30", "10:30"), ("10:00", "11:00")],
            "09:00",
            "12:00",
            30,
        )
        self.assertEqual(result, ("09:00", "09:30"))

    def test_exact_fit_at_end(self):
        result = find_earliest_available_slot(
            [("09:00", "10:30")],
            "09:00",
            "11:00",
            30,
        )
        self.assertEqual(result, ("10:30", "11:00"))

    def test_no_valid_slot(self):
        result = find_earliest_available_slot(
            [("09:00", "12:00")],
            "09:00",
            "12:00",
            15,
        )
        self.assertIsNone(result)

    def test_intervals_outside_working_hours(self):
        result = find_earliest_available_slot(
            [("07:00", "08:30"), ("10:00", "10:30"), ("17:30", "18:00")],
            "09:00",
            "11:00",
            30,
        )
        self.assertEqual(result, ("09:00", "09:30"))

    def test_duration_too_large(self):
        result = find_earliest_available_slot(
            [("09:30", "10:00")],
            "09:00",
            "10:00",
            45,
        )
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()