import unittest

from fatlib.sources import analyze
from fatlib.statistics import summarize
from fatlib.survival import restricted_mean


class Methods(unittest.TestCase):
    def test_area(self):
        self.assertEqual(restricted_mean([(6, True), (8, True)], 10), 7)
        self.assertAlmostEqual(
            restricted_mean([(2, True), (2, False), (5, True)], 4), 2 + 4 / 3
        )
        for rows in ([], [(1, False)], [(-1, True)]):
            with self.assertRaises(ValueError):
                restricted_mean(rows, 4)

    def test_statistics(self):
        self.assertEqual(analyze("statistics", b"value\n1\n2\n3\n")["sample_sd"], 1)
        self.assertIsNone(summarize([4])["sample_sd"])
        for bad in ([], [float("inf")], [True]):
            with self.assertRaises(ValueError):
                summarize(bad)

    def test_survival(self):
        table = b"group,time,event\ntreated,7,1\ncontrol,2,1\n"
        self.assertGreater(analyze("survival", table)["comparison"]["logrank_z"], 0)
        with self.assertRaises(ValueError):
            analyze("survival", table.replace(b"7,1", b"7,8"))
