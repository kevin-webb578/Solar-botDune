import contextlib
import io
import json
import math
import unittest

from app import estimate_kwh, main


class LossPrecisionTests(unittest.TestCase):
    def test_near_total_losses_preserve_small_yields(self):
        for losses in (99.99999999999999, 99.9999999999999):
            with self.subTest(losses=losses):
                # At 100 kW for one hour, kWh equals the remaining percent.
                expected = 100 - losses
                actual = estimate_kwh(100, 1, losses)
                self.assertGreater(actual, 0)
                self.assertTrue(math.isclose(
                    actual, expected, rel_tol=1e-12, abs_tol=0.0
                ))

    def test_cli_rounds_precise_near_total_loss_yield(self):
        output = io.StringIO()
        errors = io.StringIO()
        with contextlib.redirect_stdout(output):
            with contextlib.redirect_stderr(errors):
                result = main([
                    "--capacity-kw", "1e15",
                    "--sun-hours", "1",
                    "--loss-percent", "99.99999999999999",
                ])
        self.assertEqual(result, 0)
        self.assertEqual(json.loads(output.getvalue()), {"daily_kwh": 0.142})
        self.assertEqual(errors.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
