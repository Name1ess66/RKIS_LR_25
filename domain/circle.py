import math
from .figure import Figure


class Circle(Figure):
    type_name = "circle"

    def __init__(self, radius):
        r = float(radius)
        if r <= 0: 
            raise ValueError("Радиус должен быть больше 0")
        self.radius = r

    def area(self):
        return math.pi * self.radius * self.radius

    def perimeter(self):
        return 2 * math.pi * self.radius

    def params_info(self):
        return f"r={self.radius:g}"

    def to_dict(self):
        return {"type": self.type_name, "radius": self.radius}

    @classmethod
    def from_dict(cls, data):
        return cls(radius=data["radius"])
