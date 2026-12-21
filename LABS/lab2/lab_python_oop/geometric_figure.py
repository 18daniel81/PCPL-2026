from abc import ABC, abstractmethod


class GeometricFigure(ABC):
    @classmethod
    def name(cls):
        return cls.title

    @abstractmethod
    def area(self):
        pass
