"""Тест участника 5: модуль ввода/вывода и смоук-тест GUI (Tkinter)."""

import json

import pytest

from ui.input_output import format_number, parse_parameters, parse_positive_number


def test_input_output_parsing():
    assert parse_positive_number(" 2,5 ", "радиус") == 2.5
    assert parse_positive_number("3.0", "радиус") == 3.0
    assert parse_parameters(
        {"width": "4", "height": "6,5"},
        {"width": "ширина", "height": "высота"},
    ) == {"width": 4.0, "height": 6.5}
    assert format_number(12.345) == "12.35"

    with pytest.raises(ValueError, match="число"):
        parse_positive_number("abc", "радиус")


@pytest.fixture
def gui(tmp_path):
    tk = pytest.importorskip("tkinter")

    from data.figure_repository import FigureRepository
    from data.file_storage import FileStorage
    from services.figure_factory import FigureFactory
    from services.figure_manager import FigureManager
    from ui.gui import FigureApp

    root = tk.Tk()
    root.withdraw()

    manager = FigureManager(
        FigureRepository(),
        FileStorage(tmp_path / "gui_test.json"),
    )
    app = FigureApp(root, manager, FigureFactory())
    root.update_idletasks()

    yield app
    root.destroy()


def test_gui_creates_previews_and_deletes(gui, monkeypatch):
    import ui.gui as gui_module

    assert gui._all_figures == []

    gui.type_var.set("Круг")
    gui._rebuild_param_fields()
    gui._param_vars["radius"].set("2,5")
    gui._create_figure()
    gui.root.update_idletasks()

    assert len(gui._all_figures) == 1
    data = json.loads(gui.manager.data_path.read_text(encoding="utf-8"))
    assert len(data) == 1
    assert data[0]["type"] == "circle"
    assert "name" not in data[0]

    gui.tree_all.selection_set("0")
    gui._update_preview()
    gui.root.update_idletasks()
    assert len(gui.preview_canvas.find_all()) > 0

    monkeypatch.setattr(
        gui_module.messagebox,
        "askyesno",
        lambda *args, **kwargs: True,
    )

    gui.tree_all.selection_set("0")
    gui._delete_selected()
    gui.root.update_idletasks()

    assert gui._all_figures == []
    assert json.loads(gui.manager.data_path.read_text(encoding="utf-8")) == []
