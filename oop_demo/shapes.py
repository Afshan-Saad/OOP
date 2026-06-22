from math import pi

class Shape:
    def __init__(self, name):
        self._name = name

    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

    def describe(self):
        return f"{self._name} has area {self.area():.2f}"


class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self._width = width
        self._height = height

    def area(self):
        return self._width * self._height


class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self._radius = radius

    def area(self):
        return pi * self._radius ** 2
