"""Тест участника 4: JSON-хранилище и автоматическое сохранение."""

import json

import pytest

from data.figure_repository import FigureRepository
from data.file_storage import FileStorage
from services.figure_factory import FigureFactory
from services.figure_manager import FigureManager


@pytest.fixture
def factory():
    return FigureFactory()


@pytest.fixture
def manager(tmp_path):
    path = tmp_path / "figures_test.json"
    return FigureManager(FigureRepository(), FileStorage(path))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_empty_file_is_created_on_start(manager):
    assert manager.data_path.exists()
    assert manager.all() == []
    assert read_json(manager.data_path) == []


def test_add_and_remove_are_persisted(manager, factory):
    manager.add(factory.create("circle", {"radius": 2}))
    manager.add(factory.create("rectangle", {"width": 3, "height": 4}))

    data = read_json(manager.data_path)
    assert len(manager.all()) == 2
    assert len(data) == 2
    assert data[0]["type"] == "circle"
    assert "name" not in data[0]

    manager.remove(0)

    data = read_json(manager.data_path)
    assert len(manager.all()) == 1
    assert len(data) == 1
    assert data[0]["type"] == "rectangle"


def test_state_is_restored_from_file(manager, factory):
    manager.add(factory.create("rectangle", {"width": 3, "height": 4}))

    restored_manager = FigureManager(
        FigureRepository(),
        FileStorage(manager.data_path),
    )

    assert len(restored_manager.all()) == 1
    restored = restored_manager.all()[0]
    assert restored.type_name == "rectangle"
    assert restored.area() == 12


def test_save_as_and_load_from(manager, factory, tmp_path):
    export_path = tmp_path / "figures_export.json"

    manager.add(factory.create("rectangle", {"width": 3, "height": 4}))
    manager.save_as(export_path)

    exported = read_json(export_path)
    assert len(exported) == 1
    assert exported[0]["type"] == "rectangle"

    manager.add(factory.create("circle", {"radius": 1}))
    assert len(manager.all()) == 2

    loaded = manager.load_from(export_path)

    assert len(loaded) == 1
    assert len(manager.all()) == 1
    main_data = read_json(manager.data_path)
    assert len(main_data) == 1
    assert main_data[0]["type"] == "rectangle"
