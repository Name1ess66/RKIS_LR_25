from data.figure_repository import FigureRepository
from data.file_storage import FileStorage
from services.figure_factory import FigureFactory
from services.figure_manager import FigureManager
from ui.gui import run_gui


def main():
    repository = FigureRepository()
    storage = FileStorage("figures_data.json")
    manager = FigureManager(repository, storage)
    factory = FigureFactory()

    run_gui(manager, factory)


if __name__ == "__main__":
    main()
