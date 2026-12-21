import unittest
from .rectangle import Rectangle
from .circle import Circle
from .square import Square
from .figure_color import FigureColor


class FigureTests(unittest.TestCase):
    def test_rectangle(self):
        self.assertEqual(Rectangle(2, 3, "синий").area(), 6)

    def test_circle(self):
        self.assertAlmostEqual(Circle(2, "зелёный").area(), 12.56637061)

    def test_square(self):
        square = Square(2, "красный")
        self.assertEqual(square.area(), 4)
        self.assertIn("Квадрат", repr(square))

    def test_color(self):
        with self.assertRaises(ValueError):
            FigureColor(" ")
