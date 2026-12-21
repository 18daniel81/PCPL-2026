from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Rectangle:
    width: int
    height: int

    def area(self):
        return self.width * self.height


@dataclass
class Triangle:
    base: int
    height: int

    def area(self):
        return self.base * self.height / 2


class Creator(ABC):
    @abstractmethod
    def create(self, a, b):
        pass

    def calculate(self, a, b):
        return self.create(a, b).area()


class RectangleCreator(Creator):
    def create(self, a, b):
        return Rectangle(a, b)


class TriangleCreator(Creator):
    def create(self, a, b):
        return Triangle(a, b)


if __name__ == "__main__":
    for creator in (RectangleCreator(), TriangleCreator()):
        print(type(creator).__name__, creator.calculate(2, 3))
