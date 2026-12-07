from domain.circle import Circle
from domain.rectangle import Rectangle
from domain.triangle import Triangle
from domain.square import Square

 
class FigureFactory:
    """Создаёт фигуру по типу и набору параметров."""

    SUPPORTED = {
        "circle": {
            "label": "Круг",
            "params": ["radius"],
            "hints": {"radius": "радиус"},
        },
        "rectangle": {
            "label": "Прямоугольник",
            "params": ["width", "height"],
            "hints": {"width": "ширина", "height": "высота"},
        },
        "triangle": {
            "label": "Треугольник",
            "params": ["a", "b", "c"],
            "hints": {"a": "сторона a", "b": "сторона b", "c": "сторона c"},
        },
        "square": {
            "label": "Квадрат",
            "params": ["side"],
            "hints": {"side": "сторона"},
        },
    }

    def available_types(self):
        return list(self.SUPPORTED.keys())

    def type_label(self, figure_type):
        info = self.SUPPORTED.get(figure_type)
        return info["label"] if info else figure_type

    def params_for(self, figure_type):
        info = self.SUPPORTED.get(figure_type)
        if not info:
            raise ValueError("Неизвестный тип фигуры: " + str(figure_type))
        return info["params"]

    def hint_for(self, figure_type, param):
        return self.SUPPORTED[figure_type]["hints"].get(param, param)

    def create(self, figure_type, params):
        t = (figure_type or "").strip().lower()
        if t == "circle":
            return Circle(radius=params["radius"])
        if t == "rectangle":
            return Rectangle(width=params["width"], height=params["height"])
        if t == "triangle":
            return Triangle(a=params["a"], b=params["b"], c=params["c"])
        if t == "square":
            return Square(side=params["side"])
        raise ValueError(f"Неизвестный тип фигуры: {figure_type}")
