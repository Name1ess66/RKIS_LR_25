"""Графический интерфейс приложения (Tkinter/ttk)."""
 
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

from ui.input_output import (
    format_created_message,
    format_deleted_message,
    format_figure_description,
    format_figure_row,
    format_preview_info,
    parse_parameters,
)
from ui.preview import draw_figure, show_placeholder


class FigureApp:
    """Окно приложения: список фигур и создание новой фигуры."""

    TREE_COLUMNS = (
        ("num", "№", 44, "center"),
        ("type", "Тип", 110, "w"),
        ("params", "Параметры", 230, "w"),
        ("area", "Площадь", 100, "e"),
        ("perimeter", "Периметр", 100, "e"),
    )

    def __init__(self, root, manager, factory):
        self.root = root
        self.manager = manager
        self.factory = factory

        self._all_figures = []
        self._param_vars = {}
        self._param_entries = []
        self._type_items = []
        self._label_to_type = {}

        self._configure_window()
        self._configure_styles()
        self._build_interface()
        self._bind_shortcuts()
        self.refresh_all()
        self._center_window(1080, 720)

    # ------------------------------------------------------------------ настройка

    def _configure_window(self):
        self.root.title("Геометрические фигуры — ЛР №25")
        self.root.minsize(900, 600)
        self.root.option_add("*tearOff", False)

    def _configure_styles(self):
        self.style = ttk.Style(self.root)

        themes = self.style.theme_names()
        if "vista" in themes:
            self.style.theme_use("vista")
        elif "clam" in themes:
            self.style.theme_use("clam")

        self.style.configure(".", font=("Segoe UI", 10))
        self.style.configure(
            "Header.TLabel",
            font=("Segoe UI", 20, "bold"),
            foreground="#1f3b57",
        )
        self.style.configure(
            "Subheader.TLabel",
            font=("Segoe UI", 9),
            foreground="#5b6b7d",
        )
        self.style.configure(
            "Section.TLabel",
            font=("Segoe UI", 11, "bold"),
            foreground="#1f3b57",
        )
        self.style.configure(
            "Status.TLabel",
            font=("Segoe UI", 9),
            foreground="#5b6b7d",
        )
        self.style.configure("Error.TLabel", foreground="#b42318")
        self.style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"), padding=(10, 7))
        self.style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        self.style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        self.style.configure("TNotebook.Tab", padding=(16, 7))
        self.style.configure("TLabelframe.Label", font=("Segoe UI", 10, "bold"), foreground="#28445f")

    def _build_interface(self):
        tk.Frame(self.root, background="#2b6cb0", height=4).pack(fill="x")
        self._build_header()
        self._build_notebook()
        ttk.Separator(self.root, orient="horizontal").pack(fill="x", padx=18, pady=(0, 2))
        self._build_statusbar()

    def _build_header(self):
        header = ttk.Frame(self.root, padding=(22, 16, 22, 4))
        header.pack(fill="x")
        ttk.Label(header, text="Геометрические фигуры", style="Header.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="ЛР №25 · создание, расчёт и хранение фигур",
            style="Subheader.TLabel",
        ).pack(anchor="w")

    def _build_notebook(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=18, pady=(6, 4))

        self.tab_figures = ttk.Frame(self.notebook, padding=12)
        self.tab_create = ttk.Frame(self.notebook, padding=12)
        self.tab_file = ttk.Frame(self.notebook, padding=12)

        self.notebook.add(self.tab_figures, text="Список фигур")
        self.notebook.add(self.tab_create, text="Создать фигуру")
        self.notebook.add(self.tab_file, text="Файл")

        self._build_figures_tab()
        self._build_create_tab()
        self._build_file_tab()

    def _build_statusbar(self):
        status = ttk.Frame(self.root, padding=(22, 5, 22, 9))
        status.pack(fill="x")
        self.status_var = tk.StringVar(value="Готово")
        ttk.Label(status, textvariable=self.status_var, style="Status.TLabel").pack(side="left")
        ttk.Label(
            status,
            text=f"Автосохранение: {self.manager.data_path.name}",
            style="Status.TLabel",
        ).pack(side="right")

    def _bind_shortcuts(self):
        self.root.bind("<F5>", lambda event: self.refresh_all())
        self.root.bind("<Control-n>", lambda event: self._go_to_create())

    # ------------------------------------------------------------------ вкладка «Список»

    def _build_figures_tab(self):
        toolbar = ttk.Frame(self.tab_figures)
        toolbar.pack(fill="x")
        ttk.Button(
            toolbar,
            text="Добавить фигуру",
            command=self._go_to_create,
            style="Accent.TButton",
        ).pack(side="left")
        ttk.Button(toolbar, text="Обновить", command=self.refresh_all).pack(side="left", padx=(8, 0))
        ttk.Button(toolbar, text="Удалить", command=self._delete_selected).pack(side="left", padx=(8, 0))

        content = ttk.Frame(self.tab_figures)
        content.pack(fill="both", expand=True, pady=(10, 0))
        content.columnconfigure(0, weight=3)
        content.columnconfigure(1, weight=1)
        content.rowconfigure(0, weight=1)

        tree_frame = ttk.Frame(content)
        tree_frame.grid(row=0, column=0, sticky="nsew")
        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)

        self.tree_all = self._create_figure_tree(tree_frame)
        self.tree_all.grid(row=0, column=0, sticky="nsew")
        scroll = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree_all.yview)
        scroll.grid(row=0, column=1, sticky="ns")
        self.tree_all.configure(yscrollcommand=scroll.set)
        self.tree_all.bind("<<TreeviewSelect>>", lambda event: self._update_preview())

        preview_frame = ttk.LabelFrame(content, text="Предпросмотр", padding=10)
        preview_frame.grid(row=0, column=1, sticky="nsew", padx=(12, 0))
        self.preview_canvas = tk.Canvas(
            preview_frame,
            width=280,
            height=280,
            background="#fbfdff",
            highlightthickness=1,
            highlightbackground="#c9d5e3",
        )
        self.preview_canvas.pack(fill="both", expand=True)
        self.preview_canvas.bind("<Configure>", lambda event: self._update_preview())
        self.preview_info_var = tk.StringVar()
        ttk.Label(
            preview_frame,
            textvariable=self.preview_info_var,
            justify="center",
            style="Subheader.TLabel",
        ).pack(fill="x", pady=(8, 0))

    def _create_figure_tree(self, parent):
        tree = ttk.Treeview(
            parent,
            columns=[column[0] for column in self.TREE_COLUMNS],
            show="headings",
            selectmode="browse",
        )
        for key, title, width, anchor in self.TREE_COLUMNS:
            tree.heading(key, text=title)
            tree.column(
                key,
                width=width,
                anchor=anchor,
                stretch=key in ("params",),
            )
        tree.tag_configure("even", background="#ffffff")
        tree.tag_configure("odd", background="#f5f8fc")
        return tree

    def _fill_tree(self, tree, figures, select_index=None):
        items = tree.get_children()
        if items:
            tree.delete(*items)

        for index, figure in enumerate(figures):
            values = format_figure_row(
                index + 1,
                figure,
                self.factory.type_label(getattr(figure, "type_name", "")),
            )
            tree.insert(
                "",
                "end",
                iid=str(index),
                values=values,
                tags=("odd" if index % 2 else "even",),
            )

        if select_index is not None and 0 <= select_index < len(figures):
            item = str(select_index)
            tree.selection_set(item)
            tree.focus(item)
            tree.see(item)

    def _update_preview(self):
        selection = self.tree_all.selection()
        if not selection or not self._all_figures:
            show_placeholder(self.preview_canvas)
            self.preview_info_var.set("Выберите фигуру в списке")
            return

        index = int(selection[0])
        if index < 0 or index >= len(self._all_figures):
            show_placeholder(self.preview_canvas)
            self.preview_info_var.set("Выберите фигуру в списке")
            return

        figure = self._all_figures[index]
        draw_figure(self.preview_canvas, figure)
        self.preview_info_var.set(
            format_preview_info(
                figure,
                self.factory.type_label(figure.type_name),
            )
        )

    def _delete_selected(self):
        selection = self.tree_all.selection()
        if not selection or not self._all_figures:
            messagebox.showinfo("Удаление", "Выберите фигуру в списке.", parent=self.root)
            return

        index = int(selection[0])
        figure = self._all_figures[index]
        description = format_figure_description(
            figure,
            self.factory.type_label(figure.type_name),
        )

        confirmed = messagebox.askyesno(
            "Удаление",
            f"Удалить фигуру «{description}»?",
            parent=self.root,
        )
        if not confirmed:
            return

        try:
            self.manager.remove(index)
        except Exception as error:
            messagebox.showerror("Ошибка", str(error), parent=self.root)
            return

        self.refresh_all()
        self._set_status(format_deleted_message(figure, self.factory.type_label(figure.type_name)))

    # ------------------------------------------------------------------ вкладка «Создать»

    def _build_create_tab(self):
        self.tab_create.columnconfigure(0, weight=3)
        self.tab_create.columnconfigure(1, weight=1)
        self.tab_create.rowconfigure(0, weight=1)

        form = ttk.LabelFrame(self.tab_create, text="Параметры новой фигуры", padding=18)
        form.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        form.columnconfigure(1, weight=1)

        self._type_items = [
            (self.factory.type_label(type_name), type_name)
            for type_name in self.factory.available_types()
        ]
        self._label_to_type = {label: type_name for label, type_name in self._type_items}
        self.type_var = tk.StringVar(value=self._type_items[0][0])

        ttk.Label(form, text="Тип фигуры").grid(row=0, column=0, sticky="w", pady=4)
        self.type_combo = ttk.Combobox(
            form,
            textvariable=self.type_var,
            values=[label for label, _ in self._type_items],
            state="readonly",
        )
        self.type_combo.grid(row=0, column=1, sticky="ew", padx=(16, 0), pady=4)
        self.type_combo.bind("<<ComboboxSelected>>", lambda event: self._rebuild_param_fields())

        ttk.Separator(form, orient="horizontal").grid(
            row=1,
            column=0,
            columnspan=2,
            sticky="ew",
            pady=12,
        )
        ttk.Label(form, text="Размеры фигуры", style="Section.TLabel").grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="w",
        )

        self.params_frame = ttk.Frame(form)
        self.params_frame.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(6, 0))
        self.params_frame.columnconfigure(1, weight=1)

        self.create_message_var = tk.StringVar()
        ttk.Label(
            form,
            textvariable=self.create_message_var,
            style="Error.TLabel",
            wraplength=520,
        ).grid(row=4, column=0, columnspan=2, sticky="w", pady=(12, 0))

        actions = ttk.Frame(form)
        actions.grid(row=5, column=0, columnspan=2, sticky="w", pady=(12, 0))
        ttk.Button(
            actions,
            text="Создать фигуру",
            command=self._create_figure,
            style="Accent.TButton",
        ).pack(side="left")
        ttk.Button(actions, text="Очистить", command=self._reset_create_form).pack(
            side="left",
            padx=(10, 0),
        )

        help_box = ttk.LabelFrame(self.tab_create, text="Как создать фигуру", padding=18)
        help_box.grid(row=0, column=1, sticky="nsew")
        steps = [
            "Выберите тип фигуры.",
            "Введите размеры — числа больше нуля.",
            "Нажмите «Создать фигуру».",
        ]
        for number, text in enumerate(steps, start=1):
            ttk.Label(
                help_box,
                text=f"{number}. {text}",
                justify="left",
                wraplength=250,
            ).pack(anchor="w", pady=(0, 8))
        ttk.Separator(help_box, orient="horizontal").pack(fill="x", pady=8)
        ttk.Label(
            help_box,
            text="Числа можно вводить с запятой или точкой.",
            style="Subheader.TLabel",
            wraplength=250,
            justify="left",
        ).pack(anchor="w")

        self._rebuild_param_fields()

    def _current_type(self):
        return self._label_to_type.get(self.type_var.get(), self._type_items[0][1])

    def _rebuild_param_fields(self):
        for child in self.params_frame.winfo_children():
            child.destroy()
        self._param_vars = {}
        self._param_entries = []
        self.create_message_var.set("")

        figure_type = self._current_type()
        for row, parameter in enumerate(self.factory.params_for(figure_type)):
            hint = self.factory.hint_for(figure_type, parameter)
            label = hint[:1].upper() + hint[1:]
            ttk.Label(self.params_frame, text=f"{label}:").grid(
                row=row,
                column=0,
                sticky="w",
                pady=4,
            )
            variable = tk.StringVar()
            entry = ttk.Entry(self.params_frame, textvariable=variable)
            entry.grid(row=row, column=1, sticky="ew", padx=(16, 0), pady=4)
            entry.bind("<Return>", lambda event: self._create_figure())
            self._param_vars[parameter] = variable
            self._param_entries.append(entry)

        self.params_frame.columnconfigure(1, weight=1)
        if self._param_entries:
            self._param_entries[0].focus_set()

    def _create_figure(self):
        try:
            figure_type = self._current_type()
            raw_values = {
                parameter: variable.get()
                for parameter, variable in self._param_vars.items()
            }
            hints = {
                parameter: self.factory.hint_for(figure_type, parameter)
                for parameter in raw_values
            }
            parameters = parse_parameters(raw_values, hints)

            figure = self.factory.create(figure_type, parameters)
            self.manager.add(figure)
            new_index = self.manager.count() - 1
            self.refresh_all(select_index=new_index)
            self.notebook.select(self.tab_figures)
            self._set_status(
                format_created_message(
                    figure,
                    self.factory.type_label(figure.type_name),
                )
            )

            self.create_message_var.set("")
            for variable in self._param_vars.values():
                variable.set("")
        except Exception as error:
            self.create_message_var.set(str(error))

    def _reset_create_form(self):
        for variable in self._param_vars.values():
            variable.set("")
        self.create_message_var.set("")
        if self._param_entries:
            self._param_entries[0].focus_set()

    def _go_to_create(self):
        self.notebook.select(self.tab_create)
        if self._param_entries:
            self._param_entries[0].focus_set()

    # ------------------------------------------------------------------ вкладка «Файл»

    def _build_file_tab(self):
        frame = ttk.LabelFrame(self.tab_file, text="Сохранение и загрузка", padding=20)
        frame.pack(fill="both", expand=True)

        actions = ttk.Frame(frame)
        actions.pack(anchor="w")
        ttk.Button(
            actions,
            text="Сохранить в другой файл...",
            command=self._save_as,
            style="Accent.TButton",
        ).pack(side="left")
        ttk.Button(
            actions,
            text="Загрузить из файла...",
            command=self._load_from_file,
        ).pack(side="left", padx=(12, 0))

        self.file_message_var = tk.StringVar(value="")
        ttk.Label(
            frame,
            textvariable=self.file_message_var,
            style="Subheader.TLabel",
            wraplength=760,
            justify="left",
        ).pack(anchor="w", pady=(16, 0))

    def _save_as(self):
        path = filedialog.asksaveasfilename(
            parent=self.root,
            title="Сохранить фигуры в другой файл",
            defaultextension=".json",
            filetypes=[("JSON-файлы", "*.json"), ("Все файлы", "*.*")],
            initialfile="figures_export.json",
        )
        if not path:
            return

        try:
            saved_path = self.manager.save_as(path)
        except Exception as error:
            messagebox.showerror("Ошибка сохранения", str(error), parent=self.root)
            return

        self.file_message_var.set(f"Сохранено: {saved_path}")
        self._set_status(f"Сохранено в файл: {saved_path}")

    def _load_from_file(self):
        path = filedialog.askopenfilename(
            parent=self.root,
            title="Загрузить фигуры из файла",
            filetypes=[("JSON-файлы", "*.json"), ("Все файлы", "*.*")],
        )
        if not path:
            return

        if self._all_figures:
            proceed = messagebox.askyesno(
                "Загрузка",
                "Текущий список фигур будет заменён. Продолжить?",
                parent=self.root,
            )
            if not proceed:
                return

        try:
            figures = self.manager.load_from(path)
        except Exception as error:
            messagebox.showerror("Ошибка загрузки", str(error), parent=self.root)
            return

        self.refresh_all(select_index=0 if figures else None)
        self.notebook.select(self.tab_figures)
        self.file_message_var.set(f"Загружено: {path}")
        self._set_status(f"Загружено фигур: {len(figures)}")

    # ------------------------------------------------------------------ общее

    def refresh_all(self, select_index=None):
        self._all_figures = self.manager.all()
        self._fill_tree(self.tree_all, self._all_figures, select_index=select_index)
        self._update_preview()
        self._set_status(f"Фигур в списке: {len(self._all_figures)}")

    def _set_status(self, text):
        self.status_var.set(text)

    def _center_window(self, width, height):
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        width = min(width, max(900, screen_width - 80))
        height = min(height, max(600, screen_height - 100))
        x = max((screen_width - width) // 2, 0)
        y = max((screen_height - height) // 2 - 20, 0)
        self.root.geometry(f"{width}x{height}+{x}+{y}")


def run_gui(manager, factory):
    root = tk.Tk()
    FigureApp(root, manager, factory)
    root.mainloop()
