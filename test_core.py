import contextlib
import io
import json
import math
import unittest

from app import estimate_kwh, main


class SolarYieldTests(unittest.TestCase):
    def test_default_losses(self):
        self.assertAlmostEqual(estimate_kwh(5, 4), 17.2)

    def test_custom_losses(self):
        self.assertAlmostEqual(estimate_kwh(3, 5, 20), 12.0)

    def test_boundaries(self):
        self.assertEqual(estimate_kwh(1, 0), 0)
        self.assertEqual(estimate_kwh(1, 24, 0), 24)
        self.assertEqual(estimate_kwh(1, 24, 100), 0)

    def test_negative_zero_sun_hours_produce_positive_zero(self):
        for loss_percent in (0, 14, 100):
            with self.subTest(loss_percent=loss_percent):
                energy = estimate_kwh(5, -0.0, loss_percent)
                self.assertEqual(energy, 0.0)
                self.assertEqual(math.copysign(1.0, energy), 1.0)

    def test_invalid_ranges(self):
        cases = [(0, 4, 14), (-1, 4, 14), (1, -1, 14),
                 (1, 25, 14), (1, 4, -1), (1, 4, 101)]
        for values in cases:
            with self.subTest(values=values):
                with self.assertRaises(ValueError):
                    estimate_kwh(*values)

    def test_nonfinite_inputs(self):
        for invalid in (float("nan"), float("inf"), float("-inf")):
            for position in range(3):
                values = [1, 4, 14]
                values[position] = invalid
                with self.subTest(position=position, invalid=invalid):
                    with self.assertRaises(ValueError):
                        estimate_kwh(*values)

    def test_overflow_is_rejected(self):
        with self.assertRaises(ValueError):
            estimate_kwh(1e308, 24, 0)

    def test_cli_json(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = main(["--capacity-kw", "5", "--sun-hours", "4"])
        self.assertEqual(status, 0)
        self.assertEqual(json.loads(output.getvalue()), {"daily_kwh": 17.2})

    def test_cli_negative_zero_sun_hours(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = main(["--capacity-kw", "5", "--sun-hours", "-0"])
        self.assertEqual(status, 0)
        self.assertEqual(output.getvalue(), '{"daily_kwh": 0.0}\n')

    def test_cli_rejects_invalid_capacity(self):
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors):
            with self.assertRaises(SystemExit) as raised:
                main(["--capacity-kw", "0", "--sun-hours", "4"])
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("capacity must be greater than zero", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
