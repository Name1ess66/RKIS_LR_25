# Блок-схема программы

Точка входа: `main.py`.

```mermaid
flowchart TD
    A([Начало]) --> B[main.py: main]
    B --> C[Создать FigureRepository]
    C --> D[Создать FileStorage\nfigures_data.json]
    D --> E[Создать FigureManager\nrepository, storage]
    E --> F{Файл figures_data.json\nсуществует?}
    F -- Нет --> G[Создать пустой JSON-файл]
    F -- Да --> H[Загрузить список фигур из JSON]
    G --> I[Создать FigureFactory]
    H --> I
    I --> J[run_gui manager, factory]
    J --> K[Открыть главное окно\nTkinter / ttk]
    K --> L{Действие пользователя}

    L -- "Создать фигуру" --> M[Выбрать тип и ввести параметры]
    M --> N[parse_parameters / проверка ввода]
    N --> O{Данные корректны?}
    O -- Нет --> P[Показать сообщение об ошибке]
    P --> L
    O -- Да --> Q[FigureFactory.create]
    Q --> R[FigureManager.add]
    R --> S[Сохранить список в JSON]
    S --> T[Обновить таблицу,\nпредпросмотр и статус]
    T --> L

    L -- "Удалить фигуру" --> U[Выбрать фигуру в таблице]
    U --> V{Подтверждение\nудаления?}
    V -- Нет --> L
    V -- Да --> W[FigureManager.remove]
    W --> S

    L -- "Сохранить копию" --> X[Выбрать путь сохранения]
    X --> Y[FileStorage.save]
    Y --> T

    L -- "Загрузить файл" --> Z[Выбрать JSON-файл]
    Z --> AA{Подтверждение\nзамены списка?}
    AA -- Нет --> L
    AA -- Да --> AB[FigureManager.load_from]
    AB --> S

    L -- "Выход" --> AC([Конец])
```
