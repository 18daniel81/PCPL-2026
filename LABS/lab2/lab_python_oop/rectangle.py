from .geometric_figure import GeometricFigure
from .figure_color import FigureColor


class Rectangle(GeometricFigure):
    title = "Прямоугольник"

    def __init__(self, width, height, color):
        self.width = width
        self.height = height
        self.color = FigureColor(color)

    def area(self):
        return self.width * self.height

    def __repr__(self):
        return "{} {}×{}, цвет {}, S = {:.2f}".format(
            self.name(), self.width, self.height,
            self.color.value, self.area())
