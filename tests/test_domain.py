import unittest
from app.domain import InvalidObservation, validate_observation, compare
from app.fixtures import OBSERVATIONS

class ObservationTests(unittest.TestCase):
    def test_sorted_verified(self):
        points = compare(list(reversed(OBSERVATIONS)), "LDL_C")
        self.assertEqual(len(points), 4)
        self.assertEqual([x["date"] for x in points], sorted(x["date"] for x in points))
    def test_excludes_unverified(self):
        extra = {**OBSERVATIONS[0], "verified": False}
        self.assertEqual(len(compare(OBSERVATIONS + [extra], "LDL_C")), 4)
    def test_reject_incompatible_unit(self):
        with self.assertRaises(InvalidObservation):
            validate_observation({**OBSERVATIONS[0], "unit": "mg/dL"})
    def test_reject_bool_value(self):
        with self.assertRaises(InvalidObservation):
            validate_observation({**OBSERVATIONS[0], "value": True})
    def test_reject_missing_source(self):
        with self.assertRaises(InvalidObservation):
            validate_observation({**OBSERVATIONS[0], "source_id": ""})
    def test_reject_invalid_date(self):
        with self.assertRaises(InvalidObservation):
            validate_observation({**OBSERVATIONS[0], "date": "2026-02-30"})
    def test_reject_unknown_code(self):
        with self.assertRaises(InvalidObservation):
            compare(OBSERVATIONS, "UNKNOWN")
    def test_reject_nan(self):
        with self.assertRaises(InvalidObservation):
            validate_observation({**OBSERVATIONS[0], "value": float("nan")})
if __name__ == "__main__":
    unittest.main()
