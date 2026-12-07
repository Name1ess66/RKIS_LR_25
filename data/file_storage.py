import json
from pathlib import Path

from domain.circle import Circle
from domain.rectangle import Rectangle
from domain.triangle import Triangle
from domain.square import Square

 
# соответствие типа фигуры классу (для загрузки из файла)
TYPE_MAP = {
    "circle": Circle,
    "rectangle": Rectangle,
    "triangle": Triangle,
    "square": Square,
}


class FileStorage:
    def __init__(self, path="figures_data.json"):
        self.path = Path(path)

    def save(self, figures, path=None):
        target = Path(path) if path else self.path
        payload = [f.to_dict() for f in figures]
        target.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        return target

    def load(self, path=None):
        target = Path(path) if path else self.path
        if not target.exists():
            raise FileNotFoundError(f"Файл не найден: {target}")

        raw = json.loads(target.read_text(encoding="utf-8"))
        if not isinstance(raw, list):
            raise ValueError("Некорректный формат файла: ожидается список фигур")

        figures = []
        for item in raw:
            fig_type = item.get("type")
            cls = TYPE_MAP.get(fig_type)
            if cls is None:
                raise ValueError(f"Неизвестный тип фигуры в файле: {fig_type}")
            figures.append(cls.from_dict(item))
        return figures
