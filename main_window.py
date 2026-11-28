from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

from bst import BinarySearchTree, DuplicateNodeError, MaxDepthExceededError
from theme import (
    BACKGROUND,
    BORDER,
    CLEAR,
    EDGE,
    EXIT,
    FOUND,
    INPUT,
    NODE_FONT,
    PANEL,
    PRIMARY,
    PRIMARY_HOVER,
    SEARCH_PATH,
    TEXT_MUTED,
    TEXT_PRIMARY,
    TRAVERSAL,
    UI_FONT,
)


class MainWindow(tk.Frame):
    def __init__(self, master: tk.Tk) -> None:
        super().__init__(master, bg=BACKGROUND)
        self.master = master
        self.tree = BinarySearchTree()
        self.search_path: list[int] = []
        self.found_value: int | None = None

        self.master.title("Fase4HectorGarcia — BST Explorer")
        self.master.geometry("1280x760")
        self.master.minsize(900, 620)
        self.master.configure(bg=BACKGROUND)
        self.pack(fill=tk.BOTH, expand=True)

        self._create_header()
        self._create_body()
        self._create_status_bar()
        self.redraw_all()

        self.master.bind("<Configure>", self._on_configure)
        self.value_entry.focus_set()

    def _create_header(self) -> None:
        header = tk.Frame(self, bg=PANEL, height=66)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        tk.Label(
            header,
            text="BST Explorer — Binary Search Tree",
            bg=PANEL,
            fg=TEXT_PRIMARY,
            font=(UI_FONT, 17, "bold"),
        ).pack(side=tk.LEFT, padx=22)

        tk.Label(
            header,
            text="Héctor Jaime García Pizano | Data Structures 301305",
            bg=PANEL,
            fg=TEXT_MUTED,
            font=(UI_FONT, 10),
        ).pack(side=tk.RIGHT, padx=22)

    def _create_body(self) -> None:
        body = tk.Frame(self, bg=BACKGROUND)
        body.pack(fill=tk.BOTH, expand=True, padx=12, pady=10)

        self._create_sidebar(body)

        right = tk.Frame(body, bg=BACKGROUND)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        bst_panel = self._panel(right, "BST Tree (max 4 levels)")
        bst_panel.pack(fill=tk.BOTH, expand=True, pady=(0, 8))

        self.bst_canvas = tk.Canvas(
            bst_panel,
            bg=BACKGROUND,
            highlightthickness=0,
        )
        self.bst_canvas.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))

        bottom = tk.Frame(right, bg=BACKGROUND, height=180)
        bottom.pack(fill=tk.X)
        bottom.pack_propagate(False)

        self.preorder_canvas = self._traversal_panel(bottom, "Pre-order")
        self.inorder_canvas = self._traversal_panel(bottom, "In-order")
        self.postorder_canvas = self._traversal_panel(bottom, "Post-order")

    def _create_sidebar(self, parent: tk.Frame) -> None:
        sidebar = tk.Frame(parent, bg=PANEL, width=220)
        sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="Controls",
            bg=PANEL,
            fg=TEXT_PRIMARY,
            font=(UI_FONT, 13, "bold"),
        ).pack(anchor="w", padx=14, pady=(12, 14))

        tk.Label(
            sidebar,
            text="Node Value (Integer)",
            bg=PANEL,
            fg=TEXT_MUTED,
            font=(UI_FONT, 9),
        ).pack(anchor="w", padx=14)

        self.value_entry = tk.Entry(
            sidebar,
            bg=INPUT,
            fg=TEXT_PRIMARY,
            insertbackground=TEXT_PRIMARY,
            relief=tk.FLAT,
            font=(UI_FONT, 11),
        )
        self.value_entry.pack(fill=tk.X, padx=14, pady=(5, 12), ipady=7)
        self.value_entry.bind("<Return>", lambda _event: self.add_node())

        buttons = (
            ("+ Add Node", PRIMARY, PRIMARY_HOVER, TEXT_PRIMARY, self.add_node),
            ("Search Node", FOUND, FOUND, TEXT_PRIMARY, self.search_node),
            ("Clear Tree", CLEAR, CLEAR, TEXT_PRIMARY, self.clear_tree),
            ("Exit", EXIT, EXIT, TEXT_PRIMARY, self.exit_app),
        )
        for text, background, hover, foreground, command in buttons:
            tk.Button(
                sidebar,
                text=text,
                command=command,
                bg=background,
                fg=foreground,
                activebackground=hover,
                activeforeground=foreground,
                relief=tk.FLAT,
                cursor="hand2",
                font=(UI_FONT, 10, "bold"),
            ).pack(fill=tk.X, padx=14, pady=4, ipady=7)

        tk.Label(
            sidebar,
            text="Tree Statistics",
            bg=PANEL,
            fg=TEXT_PRIMARY,
            font=(UI_FONT, 12, "bold"),
        ).pack(anchor="w", padx=14, pady=(14, 5))

        self.nodes_label = tk.Label(
            sidebar, text="Nodes: 0", bg=PANEL, fg=TEXT_MUTED,
            font=(NODE_FONT, 10), anchor="w",
        )
        self.nodes_label.pack(fill=tk.X, padx=14, pady=2)
        self.height_label = tk.Label(
            sidebar, text="Height: 0", bg=PANEL, fg=TEXT_MUTED,
            font=(NODE_FONT, 10), anchor="w",
        )
        self.height_label.pack(fill=tk.X, padx=14, pady=2)
        self.root_label = tk.Label(
            sidebar, text="Root: —", bg=PANEL, fg=TEXT_MUTED,
            font=(NODE_FONT, 10), anchor="w",
        )
        self.root_label.pack(fill=tk.X, padx=14, pady=2)

        tk.Label(
            sidebar,
            text="Legend",
            bg=PANEL,
            fg=TEXT_PRIMARY,
            font=(UI_FONT, 12, "bold"),
        ).pack(anchor="w", padx=14, pady=(16, 6))

        legend_items = (
            ("Regular node", PRIMARY),
            ("Found node", FOUND),
            ("Search path", SEARCH_PATH),
            ("Traversal node", TRAVERSAL),
        )
        for text, color in legend_items:
            row = tk.Frame(sidebar, bg=PANEL)
            row.pack(fill=tk.X, padx=14, pady=3)
            dot = tk.Canvas(row, width=12, height=12, bg=PANEL, highlightthickness=0)
            dot.pack(side=tk.LEFT)
            dot.create_oval(1, 1, 11, 11, fill=color, outline=color)
            tk.Label(
                row, text=text, bg=PANEL, fg=TEXT_MUTED,
                font=(UI_FONT, 9),
            ).pack(side=tk.RIGHT)

    def _panel(self, parent: tk.Widget, title: str) -> tk.Frame:
        panel = tk.Frame(
            parent,
            bg=PANEL,
            highlightbackground=BORDER,
            highlightthickness=1,
        )
        tk.Label(
            panel,
            text=title,
            bg=PANEL,
            fg=TEXT_PRIMARY,
            font=(UI_FONT, 11, "bold"),
        ).pack(anchor="w", padx=10, pady=(7, 5))
        return panel

    def _traversal_panel(self, parent: tk.Frame, title: str) -> tk.Canvas:
        panel = self._panel(parent, title)
        panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 6))
        canvas = tk.Canvas(panel, bg=BACKGROUND, highlightthickness=0)
        canvas.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))
        return canvas

    def _create_status_bar(self) -> None:
        bar = tk.Frame(self, bg=PANEL, height=32)
        bar.pack(fill=tk.X, side=tk.BOTTOM)
        bar.pack_propagate(False)
        self.status_label = tk.Label(
            bar,
            text="Ready.",
            bg=PANEL,
            fg=TEXT_MUTED,
            font=(UI_FONT, 9),
            anchor="w",
        )
        self.status_label.pack(fill=tk.X, padx=14, pady=6)

    def _on_configure(self, _event: tk.Event) -> None:
        self.master.after_idle(self.redraw_all)

    def parse_value(self) -> int | None:
        raw = self.value_entry.get()
        try:
            return int(raw)
        except (TypeError, ValueError):
            messagebox.showerror(
                "Invalid Input",
                f"'{raw}' is not a valid integer.\n"
                "Only whole numbers are accepted (e.g., 10, -5, 42).",
            )
            self.value_entry.focus_set()
            return None

    def add_node(self) -> None:
        value = self.parse_value()
        if value is None:
            return

        try:
            self.tree.insert(value)
        except DuplicateNodeError as error:
            messagebox.showwarning("Duplicate Value", str(error))
        except MaxDepthExceededError:
            messagebox.showerror(
                "Maximum Depth Reached",
                f"Cannot insert node {value}.\n"
                "This tree is limited to 4 levels.\n"
                "Adding this node would create a level 5.\n"
                "Clear the tree or choose a different value.",
            )
        else:
            self.search_path = []
            self.found_value = None
            self.value_entry.delete(0, tk.END)
            self.status_label.configure(text=f"Node {value} added successfully.")
            self.redraw_all()

    def search_node(self) -> None:
        value = self.parse_value()
        if value is None:
            return
        if self.tree.root is None:
            messagebox.showwarning(
                "Empty Tree",
                "The tree is currently empty. Add nodes before searching.",
            )
            return

        found, path = self.tree.search(value)
        self.search_path = path
        self.found_value = value if found else None
        self.redraw_bst()

        path_text = " → ".join(map(str, path))
        if found:
            messagebox.showinfo(
                "Node Found",
                f"Node {value} was found in the tree.\nSearch path: {path_text}",
            )
            self.status_label.configure(text=f"Node {value} found successfully.")
        else:
            messagebox.showwarning(
                "Node Not Found",
                f"Node {value} does not exist in the tree.\n"
                f"Search path: {path_text}",
            )
            self.status_label.configure(text=f"Node {value} was not found.")

    def clear_tree(self) -> None:
        self.tree.clear()
        self.search_path = []
        self.found_value = None
        self.value_entry.delete(0, tk.END)
        self.status_label.configure(text="Tree cleared successfully.")
        self.redraw_all()

    def exit_app(self) -> None:
        self.master.destroy()

    def update_statistics(self) -> None:
        root_value = self.tree.get_root_value()
        self.nodes_label.configure(text=f"Nodes: {self.tree.count_nodes()}")
        self.height_label.configure(text=f"Height: {self.tree.get_height()}")
        self.root_label.configure(
            text=f"Root: {'—' if root_value is None else root_value}"
        )

    def redraw_all(self) -> None:
        self.update_statistics()
        self.redraw_bst()
        self.draw_traversal(self.preorder_canvas, self.tree.preorder(), "Pre-order")
        self.draw_traversal(self.inorder_canvas, self.tree.inorder(), "In-order")
        self.draw_traversal(self.postorder_canvas, self.tree.postorder(), "Post-order")

    def redraw_bst(self) -> None:
        canvas = self.bst_canvas
        canvas.delete("all")
        canvas.update_idletasks()
        width = max(canvas.winfo_width(), 300)
        height = max(canvas.winfo_height(), 300)

        if self.tree.root is None:
            canvas.create_text(
                width // 2,
                height // 2,
                text="Empty tree",
                fill=TEXT_MUTED,
                font=(UI_FONT, 13),
            )
            return

        positions: dict[int, tuple[float, float]] = {}
        top = 38
        bottom = height - 38
        usable_width = max(width - 80, 160)
        radius = min(20, height / 10, usable_width / 48)

        def place(node, level: int, x: float) -> None:
            if node is None:
                return
            y = top + level * (bottom - top) / 3
            positions[node.value] = (x, y)
            offset = max(usable_width / (2 ** (level + 2)), radius + 4)
            place(node.left, level + 1, x - offset)
            place(node.right, level + 1, x + offset)

        place(self.tree.root, 0, width / 2)

        def draw_edges(node) -> None:
            if node is None:
                return
            x1, y1 = positions[node.value]
            for child in (node.left, node.right):
                if child is not None:
                    x2, y2 = positions[child.value]
                    path_edge = (
                        node.value in self.search_path
                        and child.value in self.search_path
                        and abs(
                            self.search_path.index(child.value)
                            - self.search_path.index(node.value)
                        ) == 1
                    )
                    canvas.create_line(
                        x1,
                        y1,
                        x2,
                        y2,
                        fill=SEARCH_PATH if path_edge else EDGE,
                        width=3 if path_edge else 2,
                    )
                    draw_edges(child)

        draw_edges(self.tree.root)

        for value, (x, y) in positions.items():
            if value == self.found_value:
                fill = FOUND
            elif value in self.search_path:
                fill = SEARCH_PATH
            else:
                fill = PRIMARY
            canvas.create_oval(
                x - radius,
                y - radius,
                x + radius,
                y + radius,
                fill=fill,
                outline=BORDER,
                width=2,
            )
            canvas.create_text(
                x,
                y,
                text=str(value),
                fill=TEXT_PRIMARY,
                font=(NODE_FONT, 10, "bold"),
            )

    def draw_traversal(
        self,
        canvas: tk.Canvas,
        values: list[int],
        name: str,
    ) -> None:
        canvas.delete("all")
        canvas.update_idletasks()
        width = max(canvas.winfo_width(), 120)
        height = max(canvas.winfo_height(), 100)

        if not values:
            canvas.create_text(
                width // 2,
                height // 2,
                text=f"No {name} data",
                fill=TEXT_MUTED,
                font=(UI_FONT, 10),
            )
            return

        count = len(values)
        spacing = width / (count + 1)
        radius = max(5, min(20, spacing * 0.38, height * 0.22))
        y = height // 2

        points = [(spacing * (index + 1), y) for index in range(count)]
        for index in range(count - 1):
            x1, y1 = points[index]
            x2, y2 = points[index + 1]
            canvas.create_line(x1, y1, x2, y2, fill=EDGE, width=2)

        for (x, y), value in zip(points, values):
            canvas.create_oval(
                x - radius,
                y - radius,
                x + radius,
                y + radius,
                fill=TRAVERSAL,
                outline=BORDER,
                width=2,
            )
            canvas.create_text(
                x,
                y,
                text=str(value),
                fill=TEXT_PRIMARY,
                font=(NODE_FONT, max(8, int(radius * 0.48)), "bold"),
            )


def main() -> None:
    root = tk.Tk()
    MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
