import math
from .geometric_figure import GeometricFigure
from .figure_color import FigureColor


class Circle(GeometricFigure):
    title = "Круг"

    def __init__(self, radius, color):
        self.radius = radius
        self.color = FigureColor(color)

    def area(self):
        return math.pi * self.radius ** 2

    def __repr__(self):
        return "{}, радиус {}, цвет {}, S = {:.2f}".format(
            self.name(), self.radius, self.color.value, self.area())
