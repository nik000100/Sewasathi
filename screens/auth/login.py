"""Screen 1 - Login (shared by clients and handymen)."""
from tkinter import messagebox

import customtkinter as ctk

from data.store import find_user
from screens.auth.base import AuthShell
from screens.auth.promo import PROMO_LOGIN
from ui.theme import F, MUTED, RED
from ui.widgets import PasswordField, btn, entry, lbl, logo


class LoginScreen(AuthShell):
    def __init__(self, parent, app):
        super().__init__(parent, app, PROMO_LOGIN)
        f = ctk.CTkFrame(self.left, fg_color="transparent")
        f.pack(pady=26)
        logo(f).pack(anchor="w", pady=(0, 26))
        lbl(f, "Welcome Back!", 26, "bold", anchor="w").pack(fill="x")
        lbl(f, "Login to continue to your account", 13, color=MUTED, anchor="w").pack(fill="x", pady=(2, 18))

        self.phone = entry(f, "📞   Enter your phone number")
        self.phone.pack(pady=6)
        self.pw = PasswordField(f, "🔒   Enter your password")
        self.pw.pack(pady=6)
        for w in (self.phone, self.pw.entry):
            w.bind("<Return>", lambda e: self.login())

        btn(f, "Forgot Password?", self.forgot, "ghost", height=26, width=130,
            font=F(12, "bold")).pack(anchor="w", pady=(2, 4))
        self.err = lbl(f, "", 12, color=RED, anchor="w", wraplength=420, justify="left")
        self.err.pack(fill="x")
        btn(f, "Log In", self.login, width=420, height=46).pack(pady=(6, 10))

        self.or_divider(f)
        btn(f, "👤  Create Account as Client", lambda: app.show_signup("client"),
            "outline_green", width=420).pack(pady=6)
        btn(f, "🛠  Create Account as Handyman", lambda: app.show_signup("handyman"),
            "outline_blue", width=420).pack(pady=6)
        self.secure_footer(f)
        lbl(f, "Demo → Client: 9800000001 / client123\nHandyman: 9810072526 / handy123",
            11, color=MUTED, justify="center").pack(pady=(14, 0))

    def forgot(self):
        messagebox.showinfo("Forgot Password",
                            "Password reset is not connected yet.\n\nIn the full version, an OTP will be "
                            "sent to your registered phone number.")

    def login(self):
        phone, pw = self.phone.get().strip(), self.pw.get()
        user = find_user(phone)
        if not phone or not pw:
            self.err.configure(text="Please enter your phone number and password.")
        elif not user or user["password"] != pw:
            self.err.configure(text="Incorrect phone number or password. Please try again.")
        else:
            self.app.user = user
            self.app.show_dashboard()
