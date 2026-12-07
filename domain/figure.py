from abc import ABC, abstractmethod


class Figure(ABC):
    """Базовый класс для всех геометрических фигур."""

    type_name: str = "figure"

    @abstractmethod
    def area(self) -> float:
        """Вернуть площадь фигуры."""
        raise NotImplementedError

    @abstractmethod
    def perimeter(self) -> float:
        """Вернуть периметр фигуры."""
        raise NotImplementedError

    @abstractmethod
    def params_info(self) -> str:
        """Строка с параметрами фигуры."""
        raise NotImplementedError

    @abstractmethod
    def to_dict(self) -> dict:
        """Сериализация в словарь для сохранения в файл."""
        raise NotImplementedError

    def info(self) -> str:
        return (
            f"{self.type_name} | "
            f"{self.params_info()} | "
            f"S={self.area():.2f} | P={self.perimeter():.2f}"
        )

    def __str__(self) -> str:
        return self.info()
