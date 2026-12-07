class FigureRepository:
    """Хранилище фигур в памяти (список).""" 

    def __init__(self):
        self._items = []

    def add(self, figure):
        self._items.append(figure)
        return figure

    def get_all(self):
        # возвращаем копию списка, чтобы снаружи не ломали хранилище напрямую
        return list(self._items)

    def get_by_index(self, index):
        if index < 0 or index >= len(self._items):
            raise IndexError("Фигура с таким номером не найдена")
        return self._items[index]

    def remove(self, index):
        if index < 0 or index >= len(self._items):
            raise IndexError("Фигура с таким номером не найдена")
        return self._items.pop(index)

    def clear(self):
        self._items.clear()

    def count(self):
        return len(self._items)

    def replace_all(self, figures):
        self._items = list(figures)
