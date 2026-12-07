from domain.figure import Figure


class Square(Figure):
    type_name = "square"

    def __init__(self, side):
        self.side = float(side)
        if self.side <= 0:
            raise ValueError("Сторона квадрата должна быть больше 0")

    def area(self):
        return self.side ** 2

    def perimeter(self):
        return 4 * self.side

    def params_info(self):
        return f"side={self.side:g}"

    def to_dict(self):
        return {"type": self.type_name, "side": self.side}

    @classmethod
    def from_dict(cls, data):
        return cls(side=data["side"])
