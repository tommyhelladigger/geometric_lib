
import unittest

import circle
import square
import rectangle
import triangle


class GeometryTests(unittest.TestCase):

    def test_circle_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_circle_area_five(self):
        self.assertAlmostEqual(circle.area(5), 78.53981633974483)

    def test_circle_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), 31.41592653589793)

    def test_square_area(self):
        self.assertEqual(square.area(4), 16)

    def test_square_perimeter(self):
        self.assertEqual(square.perimeter(4), 16)

    def test_rectangle_area(self):
        self.assertEqual(rectangle.area(3, 5), 15)

    def test_rectangle_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_rectangle_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 5), 16)

    def test_triangle_area(self):
        self.assertEqual(triangle.area(6, 4), 12)

    def test_triangle_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)


if __name__ == '__main__':
    unittest.main()
