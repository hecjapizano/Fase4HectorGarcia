import tkinter as tk

from login_window import LoginWindow
from main_window import MainWindow


def open_main_window() -> None:
    root = tk.Tk()
    MainWindow(root)
    root.mainloop()


def main() -> None:
    login = LoginWindow(on_success=open_main_window)
    login.master.mainloop()


if __name__ == "__main__":
    main()
