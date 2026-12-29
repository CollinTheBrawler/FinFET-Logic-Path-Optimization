"""Check the effort model, load cases, and reported delay comparison."""

from decimal import Decimal
import unittest

import sizing


class SizingTest(unittest.TestCase):
    """Check sizing using capacitances reconstructed from fin counts."""

    def test_worksheet_load(self):
        result = sizing.size_path(15)
        self.assertAlmostEqual(result.effort ** 3, 45)
        self.assertAlmostEqual(result.delay_tau, 16.67068, places=5)
        self.assertAlmostEqual(result.nand3_n, 42.68272, places=5)
        self.assertAlmostEqual(result.nor2_p, 67.47461, places=5)

    def test_equal_effort(self):
        for load in (1, 15, 25, 40):
            with self.subTest(load=load):
                result = sizing.size_path(load)
                nand = (result.nand3_p + result.nand3_n) / 16
                nor = (result.nor2_p + result.nor2_n) / 16
                self.assertAlmostEqual(nand, result.effort)
                self.assertAlmostEqual(2 * nor / nand, result.effort)
                self.assertAlmostEqual(1.5 * load / nor, result.effort)

    def test_fixed_load_ratio(self):
        small = sizing.size_path(25, 8)
        large = sizing.size_path(25, 16)
        self.assertEqual(small.delay_tau, large.delay_tau)
        self.assertEqual(2 * small.nor2_n, large.nor2_n)
        self.assertAlmostEqual(small.delay_tau, 18.65149, places=5)

    def test_archived_delays(self):
        delta, percent = sizing.compare_runs()
        self.assertEqual(delta, Decimal("0.284"))
        self.assertEqual(round(percent, 2), Decimal("1.17"))

    def test_invalid_inputs(self):
        for load in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                sizing.size_path(load)
        with self.assertRaises(ValueError):
            sizing.size_path(15, 0)


if __name__ == "__main__":
    unittest.main()
