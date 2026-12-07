from .figure import Figure


class Triangle(Figure):
    type_name = "triangle"

    def __init__(self, a, b, c):
        self.a = float(a)
        self.b = float(b)
        self.c = float(c)
        self._validate()

    def _validate(self):
        for side_name, value in (("a", self.a), ("b", self.b), ("c", self.c)):
            if value <= 0:
                raise ValueError("Сторона {} должна быть > 0".format(side_name))
        sides = sorted([self.a, self.b, self.c])
        if sides[0] + sides[1] <= sides[2]:
            raise ValueError("Треугольник с такими сторонами не существует")

    def perimeter(self):
        return self.a + self.b + self.c

    def area(self):
        # Формула Герона
        p = self.perimeter() / 2
        return (p * (p - self.a) * (p - self.b) * (p - self.c)) ** 0.5

    def params_info(self):
        return "a=%g, b=%g, c=%g" % (self.a, self.b, self.c)

    def to_dict(self):
        return {
            "type": self.type_name,
            "a": self.a,
            "b": self.b,
            "c": self.c,
        }

    @staticmethod
    def from_dict(data):
        return Triangle(data["a"], data["b"], data["c"])
