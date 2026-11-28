from __future__ import annotations

import tkinter as tk
from tkinter import messagebox
from typing import Callable

from theme import (
    BACKGROUND,
    BORDER,
    INPUT,
    PANEL,
    PRIMARY,
    PRIMARY_HOVER,
    TEXT_MUTED,
    TEXT_PRIMARY,
    UI_FONT,
)

class LoginWindow:
    def __init__(
        self,
        master: tk.Tk | None = None,
        on_success: Callable[[], None] | None = None,
    ) -> None:
        self.master = master if master is not None else tk.Tk()
        self.on_success = on_success
        self.password_visible = False

        self.master.title("Fase4HectorGarcia — Login")
        self.master.geometry("460x540")
        self.master.resizable(False, False)
        self.master.configure(bg=BACKGROUND)

        self._center_window()
        self._create_widgets()
        self.password_entry.focus_set()

    def _center_window(self) -> None:
        self.master.update_idletasks()
        width = 460
        height = 540
        screen_width = self.master.winfo_screenwidth()
        screen_height = self.master.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.master.geometry(f"{width}x{height}+{x}+{y}")

    def _create_widgets(self) -> None:
        container = tk.Frame(self.master, bg=BACKGROUND, padx=34, pady=24)
        container.pack(fill=tk.BOTH, expand=True)

        title = tk.Label(
            container,
            text="BST Explorer",
            bg=BACKGROUND,
            fg=TEXT_PRIMARY,
            font=(UI_FONT, 25, "bold"),
        )
        title.pack(pady=(2, 2))

        subtitle = tk.Label(
            container,
            text="Binary Search Tree — Phase 4",
            bg=BACKGROUND,
            fg=TEXT_MUTED,
            font=(UI_FONT, 10),
        )
        subtitle.pack(pady=(0, 20))

        info_card = tk.Frame(
            container,
            bg=PANEL,
            highlightbackground=BORDER,
            highlightcolor=PRIMARY,
            highlightthickness=2,
            bd=0,
            padx=16,
            pady=12,
        )
        info_card.pack(fill=tk.X)

        info_items = (
            ("Application", "Fase4HectorGarcia"),
            ("Student", "Héctor Jaime García Pizano"),
            ("Course", "Data Structures • 301305"),
            ("Date", "November 27, 2026"),
        )
        for label, value in info_items:
            row = tk.Frame(info_card, bg=PANEL)
            row.pack(fill=tk.X, pady=3)
            tk.Label(
                row,
                text=f"{label}:",
                bg=PANEL,
                fg=PRIMARY,
                font=(UI_FONT, 10, "bold"),
                width=12,
                anchor="w",
            ).pack(side=tk.LEFT)
            tk.Label(
                row,
                text=value,
                bg=PANEL,
                fg=TEXT_PRIMARY,
                font=(UI_FONT, 10),
                anchor="w",
            ).pack(side=tk.LEFT, fill=tk.X, expand=True)

        password_label = tk.Label(
            container,
            text="Enter Password",
            bg=BACKGROUND,
            fg=TEXT_PRIMARY,
            font=(UI_FONT, 11, "bold"),
        )
        password_label.pack(anchor="w", pady=(22, 7))

        password_frame = tk.Frame(container, bg=PANEL, padx=2, pady=2)
        password_frame.pack(fill=tk.X)

        self.password_entry = tk.Entry(
            password_frame,
            show="•",
            bg=INPUT,
            fg=TEXT_PRIMARY,
            insertbackground=TEXT_PRIMARY,
            relief=tk.FLAT,
            font=(UI_FONT, 13),
            bd=0,
        )
        self.password_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(8, 4), ipady=9)
        self.password_entry.bind("<Return>", lambda _event: self.login())

        self.eye_button = tk.Button(
            password_frame,
            text="◉",
            command=self.toggle_password,
            bg=INPUT,
            fg=PRIMARY,
            activebackground=PRIMARY_HOVER,
            activeforeground=TEXT_PRIMARY,
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            width=3,
            font=(UI_FONT, 11),
        )
        self.eye_button.pack(side=tk.RIGHT, padx=(0, 4), ipady=7)

        helper = tk.Label(
            container,
            text="Password is masked (••••)",
            bg=BACKGROUND,
            fg=TEXT_MUTED,
            font=(UI_FONT, 9),
        )
        helper.pack(anchor="w", pady=(6, 14))

        access_button = tk.Button(
            container,
            text="Access BST Explorer →",
            command=self.login,
            bg=PRIMARY,
            fg=TEXT_PRIMARY,
            activebackground=PRIMARY_HOVER,
            activeforeground=TEXT_PRIMARY,
            relief=tk.FLAT,
            bd=0,
            cursor="hand2",
            font=(UI_FONT, 11, "bold"),
        )
        access_button.pack(fill=tk.X, ipady=10)

        footer = tk.Label(
            container,
            text="UNAD • ECBTI • Systems Engineering",
            bg=BACKGROUND,
            fg=TEXT_MUTED,
            font=(UI_FONT, 9),
        )
        footer.pack(side=tk.BOTTOM, pady=(10, 0))

    def toggle_password(self) -> None:
        self.password_visible = not self.password_visible
        self.password_entry.configure(show="" if self.password_visible else "•")
        self.eye_button.configure(text="○" if self.password_visible else "◉")
        self.password_entry.focus_set()

    def login(self) -> None:
        password = self.password_entry.get()
        if password != "UNAD":
            messagebox.showerror("Invalid Password", "Invalid password. Try again.")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus_set()
            return

        self.master.destroy()
        if self.on_success is not None:
            self.on_success()


def open_login_window(on_success: Callable[[], None] | None = None) -> LoginWindow:
    return LoginWindow(on_success=on_success)


def main() -> None:
    def open_bst_explorer() -> None:
        from main_window import MainWindow

        root = tk.Tk()
        MainWindow(root)
        root.mainloop()

    login = open_login_window(open_bst_explorer)
    login.master.mainloop()


if __name__ == "__main__":
    main()
