"""Тест участника 1: базовая фигура/каркас и проверка полиморфизма."""

from domain.circle import Circle
from domain.rectangle import Rectangle


def test_figures_share_base_interface():
    figures = [Circle(2), Rectangle(3, 4)]

    for figure in figures:
        assert figure.area() > 0
        assert figure.perimeter() > 0
        assert figure.info().startswith(figure.type_name)
        assert "S=" in figure.info()
        assert "P=" in figure.info()
