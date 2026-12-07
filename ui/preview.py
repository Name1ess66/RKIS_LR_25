"""Отрисовка фигур на Canvas (слой представления)."""
 
import math

SHAPE_FILL = "#dbeafe"
SHAPE_OUTLINE = "#2b6cb0"
PLACEHOLDER_COLOR = "#8a9bb0"


def _canvas_size(canvas):
    width = canvas.winfo_width()
    height = canvas.winfo_height()
    if width <= 1:
        try:
            width = int(float(canvas.cget("width")))
        except Exception:
            width = 320
    if height <= 1:
        try:
            height = int(float(canvas.cget("height")))
        except Exception:
            height = 260
    return max(width, 10), max(height, 10)


def show_placeholder(canvas, text="Выберите фигуру\nв списке"):
    canvas.delete("all")
    width, height = _canvas_size(canvas)
    canvas.create_text(
        width / 2,
        height / 2,
        text=text,
        fill=PLACEHOLDER_COLOR,
        font=("Segoe UI", 10),
        justify="center",
    )


def draw_figure(canvas, figure):
    """Рисует фигуру в центре canvas с автоматическим масштабированием."""
    canvas.delete("all")
    if figure is None:
        show_placeholder(canvas)
        return

    width, height = _canvas_size(canvas)
    margin = 28
    cx = width / 2
    cy = height / 2
    available_width = max(width - 2 * margin, 10)
    available_height = max(height - 2 * margin, 10)

    kind = getattr(figure, "type_name", "")

    if kind == "circle":
        diameter = 2 * figure.radius
        scale = min(available_width / diameter, available_height / diameter)
        radius = figure.radius * scale
        canvas.create_oval(
            cx - radius,
            cy - radius,
            cx + radius,
            cy + radius,
            fill=SHAPE_FILL,
            outline=SHAPE_OUTLINE,
            width=2,
        )
        return

    if kind in ("rectangle", "square"):
        model_width = getattr(figure, "width", None)
        model_height = getattr(figure, "height", None)
        if model_width is None or model_height is None:
            side = getattr(figure, "side", 1)
            model_width = model_height = side
        scale = min(available_width / model_width, available_height / model_height)
        draw_width = model_width * scale
        draw_height = model_height * scale
        canvas.create_rectangle(
            cx - draw_width / 2,
            cy - draw_height / 2,
            cx + draw_width / 2,
            cy + draw_height / 2,
            fill=SHAPE_FILL,
            outline=SHAPE_OUTLINE,
            width=2,
        )
        return

    if kind == "triangle":
        a, b, c = figure.a, figure.b, figure.c
        # раскладываем треугольник по сторонам: основание c, вершина сверху
        x = (b * b + c * c - a * a) / (2 * c)
        y = math.sqrt(max(b * b - x * x, 0.0))
        points = [(0.0, 0.0), (c, 0.0), (x, -y)]

        min_x = min(px for px, _ in points)
        max_x = max(px for px, _ in points)
        min_y = min(py for _, py in points)
        max_y = max(py for _, py in points)

        span_x = max(max_x - min_x, 1e-9)
        span_y = max(max_y - min_y, 1e-9)
        scale = min(available_width / span_x, available_height / span_y)
        mid_x = (min_x + max_x) / 2
        mid_y = (min_y + max_y) / 2

        mapped = []
        for px, py in points:
            mapped.extend([cx + (px - mid_x) * scale, cy + (py - mid_y) * scale])

        canvas.create_polygon(
            *mapped,
            fill=SHAPE_FILL,
            outline=SHAPE_OUTLINE,
            width=2,
        )
        return

    show_placeholder(canvas, "Предпросмотр для этого типа\nне поддерживается")
