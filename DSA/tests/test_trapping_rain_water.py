import unittest

from DSA.Arrays.trapping_rain_water import trapped_water


class TestTrappedWater(unittest.TestCase):
    def test_short_profiles(self):
        for heights in ([], [2], [3, 1]):
            with self.subTest(heights=heights):
                self.assertEqual(trapped_water(heights), 0)

    def test_no_basins(self):
        for heights in ([1, 2, 3], [3, 2, 1], [2, 2, 2]):
            with self.subTest(heights=heights):
                self.assertEqual(trapped_water(heights), 0)

    def test_shorter_wall_limits_the_water_level(self):
        self.assertEqual(trapped_water([5, 0, 1, 3]), 5)
        self.assertEqual(trapped_water([3, 1, 0, 5]), 5)

    def test_multiple_basins(self):
        self.assertEqual(trapped_water([3, 0, 0, 2, 0, 4]), 10)
        self.assertEqual(trapped_water([7, 4, 0, 9]), 10)

    def test_preserves_input(self):
        heights = [2, 0, 2]
        self.assertEqual(trapped_water(heights), 2)
        self.assertEqual(heights, [2, 0, 2])
