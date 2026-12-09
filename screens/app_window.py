"""The main window. It only decides WHICH screen is visible."""
from tkinter import messagebox

import customtkinter as ctk

from screens.auth.login import LoginScreen
from screens.auth.signup import SignupScreen
from screens.dashboard import Dashboard
from ui.theme import BG


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sewasathi – Trusted Hands for Every Home")
        self.geometry("1280x800")
        self.minsize(1100, 700)
        self.configure(fg_color=BG)
        self.user = None           # the logged-in user (a dict from data/store.py)
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True)
        self.show_login()

    def _show(self, build_screen):
        """Remove the old screen first, then build and show the new one."""
        for w in self.container.winfo_children():
            w.destroy()
        build_screen().pack(fill="both", expand=True)

    def show_login(self):
        self.user = None
        self._show(lambda: LoginScreen(self.container, self))

    def show_signup(self, role):
        self._show(lambda: SignupScreen(self.container, self, role))

    def show_dashboard(self):
        self._show(lambda: Dashboard(self.container, self))

    def logout(self):
        if messagebox.askyesno("Log out", "Do you want to log out of Sewasathi?"):
            self.show_login()
