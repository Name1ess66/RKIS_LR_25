"""Модуль ввода/вывода: проверка введённых значений и подготовка текста для экрана."""

 
def parse_positive_number(raw_value, field_name):
    """Разбирает число из поля ввода (поддерживает запятую и точку)."""
    cleaned = raw_value.strip().replace(",", ".")
    if not cleaned:
        raise ValueError(f"Заполните поле «{field_name}».")
    try:
        value = float(cleaned)
    except ValueError:
        raise ValueError(f"Поле «{field_name}» должно содержать число.")
    if value <= 0:
        raise ValueError(f"Поле «{field_name}» должно быть больше 0.")
    return value


def parse_parameters(raw_values, hints):
    """Разбирает все поля формы: {параметр: строка} -> {параметр: число}."""
    return {
        name: parse_positive_number(raw_value, hints.get(name, name))
        for name, raw_value in raw_values.items()
    }


def format_number(value):
    return f"{value:.2f}"


def format_figure_description(figure, type_label):
    params = figure.params_info()
    return f"{type_label} ({params})" if params else type_label


def format_figure_row(index, figure, type_label):
    return (
        index,
        type_label,
        figure.params_info(),
        format_number(figure.area()),
        format_number(figure.perimeter()),
    )


def format_preview_info(figure, type_label):
    return (
        f"{type_label}\n"
        f"S = {format_number(figure.area())} · P = {format_number(figure.perimeter())}"
    )


def format_created_message(figure, type_label):
    return f"Создана фигура: {format_figure_description(figure, type_label)}"


def format_deleted_message(figure, type_label):
    return f"Удалена фигура: {format_figure_description(figure, type_label)}"
