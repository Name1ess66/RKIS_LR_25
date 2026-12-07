"""Тест участника 2: круг и прямоугольник."""

import pytest

from domain.circle import Circle
from domain.rectangle import Rectangle


def test_circle_area_and_perimeter():
    circle = Circle(1)
    assert round(circle.area(), 4) == 3.1416
    assert round(circle.perimeter(), 4) == 6.2832


def test_rectangle_area_and_perimeter():
    rectangle = Rectangle(5, 2)
    assert rectangle.area() == 10
    assert rectangle.perimeter() == 14


def test_rectangle_rejects_non_positive_side():
    with pytest.raises(ValueError, match="больше 0"):
        Rectangle(0, 2)
