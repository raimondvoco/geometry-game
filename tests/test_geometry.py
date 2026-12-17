import unittest
from geometry import Point, Rectangle

class TestPoint(unittest.TestCase):
    def test_distance(self):
        point = Point(0, 0)
        point2 = Point(3, 4)
        self.assertAlmostEqual(point.distance(3, 4), 5)

    def test_distance_from_point(self):
        point = Point(0, 0)
        self.assetTrue(
            point.falls_in_rectangle(Point(0, 0), Point(5, 6))
        )
    def test_inside_rectangle(self):
        point = Point(3, 4)
        self.assertTrue(
            point.falls_in_rectangle(Point(0, 0), Point(5, 6))
        )
    def test_outside_rectangle(self):
        point = Point(7, 4)
        self.assertFalse(
            point.falls_in_rectangle(Point(0, 0), Point(5, 6))
        )