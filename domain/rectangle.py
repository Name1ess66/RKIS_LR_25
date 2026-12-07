from domain.figure import Figure

 
class Rectangle(Figure):
    type_name = "rectangle"

    def __init__(self, width, height):
        self.width = self._check_positive(width, "Ширина")
        self.height = self._check_positive(height, "Высота")

    @staticmethod
    def _check_positive(value, field_name):
        number = float(value)
        if number <= 0:
            raise ValueError(f"{field_name} должна быть больше 0")
        return number

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

    def params_info(self) -> str:
        return "a={0:g}, b={1:g}".format(self.width, self.height)

    def to_dict(self) -> dict:
        return {
            "type": self.type_name,
            "width": self.width,
            "height": self.height,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(width=data["width"], height=data["height"])
