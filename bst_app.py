"""Tkinter desktop interface for the binary search tree application."""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from bst import BinarySearchTree, DuplicateNodeError, MaxDepthExceededError


class BSTApplication(ttk.Frame):
    """Display and operate a binary search tree."""

    def __init__(self, master: tk.Tk) -> None:
        """Initialize the application interface."""
        super().__init__(master)
        self.master = master
        self.tree = BinarySearchTree()
        self.value_entry: ttk.Entry

        self.master.title("Binary Search Tree")
        self.master.geometry("900x650")
        self.master.minsize(700, 500)
        self.pack(fill=tk.BOTH, expand=True)

        self._create_controls()
        self._create_canvas()
        self._create_traversal_section()
        self._create_status_section()
        self.refresh()

    def _create_controls(self) -> None:
        """Create value entry and tree operation controls."""
        controls = ttk.Frame(self, padding=10)
        controls.pack(fill=tk.X)

        ttk.Label(controls, text="Integer value:").pack(side=tk.LEFT)
        self.value_entry = ttk.Entry(controls, width=12)
        self.value_entry.pack(side=tk.LEFT, padx=(6, 12))
        self.value_entry.bind("<Return>", lambda _event: self.insert_value())

        ttk.Button(controls, text="Insert", command=self.insert_value).pack(
            side=tk.LEFT, padx=4
        )
        ttk.Button(controls, text="Search", command=self.search_value).pack(
            side=tk.LEFT, padx=4
        )
        ttk.Button(controls, text="Clear", command=self.clear_tree).pack(
            side=tk.LEFT, padx=4
        )

    def _create_canvas(self) -> None:
        """Create the area used to draw the tree."""
        canvas_frame = ttk.Frame(self)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 8))

        self.canvas = tk.Canvas(
            canvas_frame,
            bg="white",
            highlightthickness=1,
            highlightbackground="#888888",
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

    def _create_traversal_section(self) -> None:
        """Create traversal controls and result labels."""
        section = ttk.Frame(self, padding=(10, 4))
        section.pack(fill=tk.X)

        ttk.Button(
            section, text="Preorder", command=lambda: self.show_traversal("preorder")
        ).pack(side=tk.LEFT, padx=4)
        ttk.Button(
            section, text="Inorder", command=lambda: self.show_traversal("inorder")
        ).pack(side=tk.LEFT, padx=4)
        ttk.Button(
            section,
            text="Postorder",
            command=lambda: self.show_traversal("postorder"),
        ).pack(side=tk.LEFT, padx=4)

        ttk.Label(section, text="Traversal:").pack(side=tk.LEFT, padx=(16, 4))
        self.traversal_label = ttk.Label(section, text="")
        self.traversal_label.pack(side=tk.LEFT, fill=tk.X, expand=True)

    def _create_status_section(self) -> None:
        """Create tree statistics and status text."""
        section = ttk.Frame(self, padding=(10, 4, 10, 10))
        section.pack(fill=tk.X)

        ttk.Label(section, text="Root:").pack(side=tk.LEFT)
        self.root_label = ttk.Label(section, text="None")
        self.root_label.pack(side=tk.LEFT, padx=(4, 16))

        ttk.Label(section, text="Nodes:").pack(side=tk.LEFT)
        self.nodes_label = ttk.Label(section, text="0")
        self.nodes_label.pack(side=tk.LEFT, padx=(4, 16))

        ttk.Label(section, text="Height:").pack(side=tk.LEFT)
        self.height_label = ttk.Label(section, text="0")
        self.height_label.pack(side=tk.LEFT, padx=(4, 16))

        self.status_label = ttk.Label(section, text="Ready")
        self.status_label.pack(side=tk.RIGHT)

    def parse_value(self) -> int | None:
        """Read an integer from the value field or show validation feedback."""
        text = self.value_entry.get().strip()
        try:
            return int(text)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid integer.")
            self.value_entry.focus()
            return None

    def insert_value(self) -> None:
        """Insert the entered value into the tree."""
        value = self.parse_value()
        if value is None:
            return

        try:
            self.tree.insert(value)
        except DuplicateNodeError as error:
            messagebox.showwarning("Duplicate Value", str(error))
            self.status_label.configure(text=str(error))
        except MaxDepthExceededError as error:
            messagebox.showwarning("Maximum Depth Exceeded", str(error))
            self.status_label.configure(text=str(error))
        else:
            self.status_label.configure(text=f"Inserted {value}.")
            self.value_entry.delete(0, tk.END)
            self.refresh()

    def search_value(self) -> None:
        """Search for the entered value and display its path."""
        value = self.parse_value()
        if value is None:
            return

        found, path = self.tree.search(value)
        path_text = " -> ".join(str(item) for item in path)
        if found:
            message = f"Found {value}. Search path: {path_text}"
        else:
            message = f"{value} was not found. Search path: {path_text}"
        self.status_label.configure(text=message)

    def clear_tree(self) -> None:
        """Clear all nodes from the tree."""
        self.tree.clear()
        self.traversal_label.configure(text="")
        self.status_label.configure(text="Tree cleared.")
        self.refresh()

    def show_traversal(self, traversal_name: str) -> None:
        """Display a selected traversal."""
        traversal_methods = {
            "preorder": self.tree.preorder,
            "inorder": self.tree.inorder,
            "postorder": self.tree.postorder,
        }
        values = traversal_methods[traversal_name]()
        text = ", ".join(str(value) for value in values)
        self.traversal_label.configure(text=text if text else "Empty tree")

    def refresh(self) -> None:
        """Refresh statistics and the visual representation."""
        root_value = self.tree.get_root_value()
        self.root_label.configure(text="None" if root_value is None else str(root_value))
        self.nodes_label.configure(text=str(self.tree.count_nodes()))
        self.height_label.configure(text=str(self.tree.get_height()))
        self.draw_tree()

    def draw_tree(self) -> None:
        """Draw nodes and edges across the canvas."""
        self.canvas.delete("all")
        if self.tree.root is None:
            self.canvas.create_text(
                self.canvas.winfo_width() // 2,
                self.canvas.winfo_height() // 2,
                text="The tree is empty",
                fill="#555555",
                font=("TkDefaultFont", 12),
            )
            return

        width = max(self.canvas.winfo_width(), 700)
        height = max(self.canvas.winfo_height(), 400)
        level_height = (height - 80) / 3
        ordered_values = self.tree.inorder()
        positions: dict[int, tuple[float, float]] = {}

        def assign_positions(node, level: int) -> None:
            if node is None:
                return

            y = 40 + level * level_height
            if node.left is not None:
                assign_positions(node.left, level + 1)

            index = ordered_values.index(node.value)
            x = (index + 0.5) * width / (len(ordered_values) + 1)
            positions[node.value] = (x, y)

            if node.right is not None:
                assign_positions(node.right, level + 1)

        assign_positions(self.tree.root, 0)

        def draw_edges(node) -> None:
            if node is None:
                return
            x, y = positions[node.value]
            if node.left is not None:
                child_x, child_y = positions[node.left.value]
                self.canvas.create_line(x, y, child_x, child_y, fill="#777777")
                draw_edges(node.left)
            if node.right is not None:
                child_x, child_y = positions[node.right.value]
                self.canvas.create_line(x, y, child_x, child_y, fill="#777777")
                draw_edges(node.right)

        draw_edges(self.tree.root)

        for value, (x, y) in positions.items():
            self.canvas.create_oval(
                x - 22, y - 22, x + 22, y + 22,
                fill="#4A90D9", outline="#245987", width=2,
            )
            self.canvas.create_text(
                x, y, text=str(value),
                fill="white", font=("TkDefaultFont", 10, "bold"),
            )


def main() -> None:
    """Start the Tkinter desktop application."""
    root = tk.Tk()
    BSTApplication(root)
    root.mainloop()


if __name__ == "__main__":
    main()
