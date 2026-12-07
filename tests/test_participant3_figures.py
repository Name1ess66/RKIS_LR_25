"""Тест участника 3: треугольник и квадрат."""

import pytest

from domain.square import Square
from domain.triangle import Triangle


def test_triangle_area_and_perimeter():
    triangle = Triangle(3, 4, 5)
    assert triangle.area() == 6.0
    assert triangle.perimeter() == 12.0


def test_square_area_and_perimeter():
    square = Square(4)
    assert square.area() == 16
    assert square.perimeter() == 16


def test_triangle_rejects_invalid_sides():
    with pytest.raises(ValueError, match="не существует"):
        Triangle(1, 2, 10)
