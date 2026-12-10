
import unittest

from logstats import parse_event, count_levels


class TestLogStats(unittest.TestCase):

    def test_parse_event(self):
        result = parse_event("10:00:00 INFO Program started")

        self.assertEqual(result["time"], "10:00:00")
        self.assertEqual(result["level"], "INFO")
        self.assertEqual(result["message"], "Program started")

    def test_parse_event_invalid_level(self):
        with self.assertRaises(ValueError):
            parse_event("10:00:00 UNKNOWN Something happened")

    def test_parse_event_empty_line(self):
        with self.assertRaises(ValueError):
            parse_event("")

    def test_count_levels(self):
        lines = [
            "10:00:00 INFO Started",
            "10:01:00 ERROR Failed",
            "10:02:00 INFO Running",
            "10:03:00 WARNING Attention",
            "invalid line"
        ]

        result = count_levels(lines)

        self.assertEqual(result["INFO"], 2)
        self.assertEqual(result["ERROR"], 1)
        self.assertEqual(result["WARNING"], 1)
        self.assertEqual(result["BROKEN"], 1)


if __name__ == "__main__":
    unittest.main()
