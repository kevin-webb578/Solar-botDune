import contextlib
import io
import json
import unittest

from app import main


class CliOptionTests(unittest.TestCase):
    def test_abbreviated_options_are_rejected(self):
        cases = [
            ["--capacity", "5", "--sun-hours", "4"],
            ["--capacity-kw", "5", "--sun", "4"],
            ["--capacity-kw", "5", "--sun-hours", "4", "--loss", "20"],
        ]
        for argv in cases:
            with self.subTest(argv=argv):
                output = io.StringIO()
                errors = io.StringIO()
                with contextlib.redirect_stdout(output):
                    with contextlib.redirect_stderr(errors):
                        with self.assertRaises(SystemExit) as raised:
                            main(argv)
                self.assertEqual(raised.exception.code, 2)
                self.assertEqual(output.getvalue(), "")
                self.assertIn("error:", errors.getvalue())

    def test_full_option_names_still_work(self):
        output = io.StringIO()
        errors = io.StringIO()
        with contextlib.redirect_stdout(output):
            with contextlib.redirect_stderr(errors):
                result = main([
                    "--capacity-kw", "5",
                    "--sun-hours", "4",
                    "--loss-percent", "20",
                ])
        self.assertEqual(result, 0)
        self.assertEqual(json.loads(output.getvalue()), {"daily_kwh": 16.0})
        self.assertEqual(errors.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
