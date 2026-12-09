"""Screens 2 & 3 - Sign Up (one class, the form changes for Client / Handyman)."""
from tkinter import messagebox

import customtkinter as ctk

from data.constants import SPECIALIZATIONS
from data.store import USERS, add_user, valid_phone
from screens.auth.base import AuthShell
from screens.auth.promo import PROMO_CLIENT, PROMO_HANDYMAN
from ui.theme import MUTED, RED
from ui.widgets import PasswordField, btn, dropdown, entry, lbl, logo


class SignupScreen(AuthShell):
    def __init__(self, parent, app, role):
        super().__init__(parent, app, PROMO_HANDYMAN if role == "handyman" else PROMO_CLIENT)
        self.role = role
        nice = "Handyman" if role == "handyman" else "Client"
        f = ctk.CTkFrame(self.left, fg_color="transparent")
        f.pack(pady=22)
        logo(f, 0.9).pack(anchor="w", pady=(0, 16))
        lbl(f, f"Sign up as {nice}", 26, "bold", anchor="w").pack(fill="x")
        sub = ("Join our network of trusted professionals" if role == "handyman"
               else "Create an account to book trusted professionals")
        lbl(f, sub, 13, color=MUTED, anchor="w").pack(fill="x", pady=(2, 14))

        self.name = entry(f, "👤   Full Name")
        self.name.pack(pady=5)
        self.phone = entry(f, "📞   Phone Number (e.g. 98XXXXXXXX)")
        self.phone.pack(pady=5)
        self.pw = PasswordField(f, "🔒   Password (min. 6 characters)")
        self.pw.pack(pady=5)
        self.pw2 = PasswordField(f, "🔒   Confirm Password")
        self.pw2.pack(pady=5)

        if role == "handyman":
            self.spec = dropdown(f, SPECIALIZATIONS, height=44)
            self.spec.set("Select Specialization")
            self.spec.pack(pady=5)
            self.exp = entry(f, "🛡   Experience (years)")
            self.exp.pack(pady=5)
            self.price = entry(f, "₹   Starting Price (Rs.)")
            self.price.pack(pady=5)
            self.loc = entry(f, "📍   Service Area / Location")
        else:
            self.loc = entry(f, "📍   Your Address / Location")
        self.loc.pack(pady=5)

        self.err = lbl(f, "", 12, color=RED, anchor="w", wraplength=420, justify="left")
        self.err.pack(fill="x", pady=(4, 0))
        btn(f, "Sign Up", self.signup, width=420, height=46).pack(pady=(6, 10))
        self.or_divider(f)
        btn(f, "👤  Already have an account? Log In", app.show_login, "outline_green",
            width=420).pack(pady=6)
        self.secure_footer(f)

    def signup(self):
        name, phone = self.name.get().strip(), self.phone.get().strip()
        pw, pw2, loc = self.pw.get(), self.pw2.get(), self.loc.get().strip()
        error = ""
        if len(name) < 3:
            error = "Please enter your full name."
        elif not valid_phone(phone):
            error = "Enter a valid 10-digit mobile number starting with 97 or 98."
        elif phone in USERS:
            error = "This phone number is already registered. Please log in."
        elif len(pw) < 6:
            error = "Password must be at least 6 characters."
        elif pw != pw2:
            error = "Passwords do not match."

        extra = {}
        if not error and self.role == "handyman":
            spec, exp, price = self.spec.get(), self.exp.get().strip(), self.price.get().strip()
            if spec not in SPECIALIZATIONS:
                error = "Please select your specialization."
            elif not exp.isdigit() or int(exp) > 60:
                error = "Experience must be a number of years (e.g. 3)."
            elif not price.isdigit() or int(price) <= 0:
                error = "Starting price must be a number in Rs. (e.g. 800)."
            else:
                extra = dict(specialization=spec, experience=int(exp), price=int(price))
        if not error and len(loc) < 3:
            error = "Please enter your location / service area."

        if error:
            self.err.configure(text=error)
            return
        user = add_user(self.role, name, phone, pw, loc, **extra)
        messagebox.showinfo("Welcome to Sewasathi!", f"Your account has been created, {name.split()[0]}.")
        self.app.user = user
        self.app.show_dashboard()
