import math
import unittest

from horizontal_curves import (
    check_sight_distance,
    horizontal_curve,
    minimum_radius,
    required_sight_clearance,
)


class HorizontalCurveTests(unittest.TestCase):
    def test_minimum_radius_us_and_metric(self):
        self.assertAlmostEqual(minimum_radius(60, 0.08, 0.12), 1200)
        self.assertAlmostEqual(minimum_radius(100, 0.08, 0.12, "metric"), 10000 / 25.4)

    def test_curve_elements_and_stations(self):
        curve = horizontal_curve(1000, 60, 10000)
        self.assertAlmostEqual(curve.tangent, 577.350269, places=5)
        self.assertAlmostEqual(curve.length, 1047.197551, places=5)
        self.assertAlmostEqual(curve.middle_ordinate, 133.974596, places=5)
        self.assertAlmostEqual(curve.external_distance, 154.700538, places=5)
        self.assertAlmostEqual(curve.pc_station, 9422.649731, places=5)
        self.assertAlmostEqual(curve.pt_station, 10469.847282, places=5)

    def test_sight_clearance_and_check(self):
        required = required_sight_clearance(1000, 1047.197551, 200)
        self.assertAlmostEqual(required, 4.995835, places=5)
        self.assertTrue(check_sight_distance(1000, 1047.197551, 200, 5).passes)
        self.assertFalse(check_sight_distance(1000, 1047.197551, 200, 4).passes)

    def test_long_sight_distance_branch(self):
        actual = required_sight_clearance(100, 50, 80)
        expected = 100 * (1 - math.cos(0.25)) + 15 * math.sin(0.25)
        self.assertAlmostEqual(actual, expected)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            minimum_radius(0, 0.08, 0.12)
        with self.assertRaises(ValueError):
            horizontal_curve(1000, 180, 0)
        with self.assertRaises(ValueError):
            check_sight_distance(1000, 100, 50, -1)


if __name__ == "__main__":
    unittest.main()
