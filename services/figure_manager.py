class FigureManager:
    """Связывает хранилище в памяти с JSON-файлом и сохраняет изменения."""
 
    def __init__(self, repository, storage):
        self.repository = repository
        self.storage = storage
        self._load_initial_data()

    @property
    def data_path(self):
        return self.storage.path

    def _load_initial_data(self):
        try:
            figures = self.storage.load()
        except FileNotFoundError:
            figures = []
            self.storage.save([])
        self.repository.replace_all(figures)

    def all(self):
        return self.repository.get_all()

    def add(self, figure):
        self.repository.add(figure)
        self._persist()
        return figure

    def remove(self, index):
        figure = self.repository.remove(index)
        self._persist()
        return figure

    def count(self):
        return self.repository.count()

    def save_as(self, path):
        """Сохранить копию текущего списка в указанный файл."""
        return self.storage.save(self.repository.get_all(), path=path)

    def load_from(self, path):
        """Загрузить список из указанного файла и обновить основной JSON."""
        figures = self.storage.load(path=path)
        self.repository.replace_all(figures)
        self._persist()
        return figures

    def _persist(self):
        self.storage.save(self.repository.get_all())
