"""Shared split layout for Login and Sign Up: form on the left, promo on the right."""
import customtkinter as ctk

from ui.theme import F, BG, BLUE, BLUE_LIGHT, BORDER, CARD, MUTED, PROMO_BG
from ui.widgets import card, lbl


class AuthShell(ctk.CTkFrame):
    def __init__(self, parent, app, promo):
        super().__init__(parent, fg_color=BG)
        self.app = app
        self.grid_columnconfigure(0, weight=1, uniform="half")
        self.grid_columnconfigure(1, weight=1, uniform="half")
        self.grid_rowconfigure(0, weight=1)
        self.left = ctk.CTkScrollableFrame(self, fg_color=CARD, corner_radius=0)
        self.left.grid(row=0, column=0, sticky="nsew")
        right = ctk.CTkFrame(self, fg_color=PROMO_BG, corner_radius=0)
        right.grid(row=0, column=1, sticky="nsew")
        self._build_promo(right, promo)

    def _build_promo(self, parent, p):
        wrap = ctk.CTkFrame(parent, fg_color="transparent")
        wrap.pack(fill="both", expand=True, padx=44, pady=34)
        lbl(wrap, p["h1"], 30, "bold", anchor="w").pack(fill="x")
        lbl(wrap, p["h2"], 30, "bold", BLUE, anchor="w").pack(fill="x")
        ctk.CTkFrame(wrap, width=40, height=3, fg_color=BLUE).pack(anchor="w", pady=12)
        lbl(wrap, p["sub"], 13, color=MUTED, anchor="w", justify="left", wraplength=400).pack(fill="x")

        hero = ctk.CTkFrame(wrap, fg_color="transparent")
        hero.pack(pady=16)
        lbl(hero, "🪴", 44).pack(side="left", padx=10, pady=(40, 0))
        circle = ctk.CTkFrame(hero, width=170, height=170, corner_radius=85, fg_color="white",
                              border_width=1, border_color=BORDER)
        circle.pack(side="left", padx=10)
        ctk.CTkLabel(circle, text="👷", font=F(86)).place(relx=.5, rely=.5, anchor="center")
        lbl(hero, "🧰", 44).pack(side="left", padx=10, pady=(40, 0))

        tiles = card(wrap)
        tiles.pack(fill="x", pady=(4, 12))
        tiles.grid_columnconfigure((0, 1), weight=1, uniform="t")
        for i, (icon, title, desc) in enumerate(p["features"]):
            cell = ctk.CTkFrame(tiles, fg_color="transparent")
            cell.grid(row=i // 2, column=i % 2, sticky="nw", padx=14, pady=10)
            lbl(cell, f"{icon}  {title}", 13, "bold", anchor="w").pack(anchor="w")
            lbl(cell, desc, 12, color=MUTED, anchor="w", justify="left", wraplength=190).pack(anchor="w")

        foot = ctk.CTkFrame(wrap, fg_color=BLUE_LIGHT, corner_radius=10)
        foot.pack(fill="x")
        lbl(foot, p["footer"], 12, color=BLUE, wraplength=420, justify="left").pack(padx=14, pady=10, anchor="w")

    def secure_footer(self, parent):
        box = ctk.CTkFrame(parent, fg_color="transparent")
        box.pack(pady=(22, 0))
        lbl(box, "🛡  Safe • Secure • Reliable", 12, "bold", "#475569").pack()
        lbl(box, "Your data is protected with us.", 11, color=MUTED).pack()

    def or_divider(self, parent):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=6)
        ctk.CTkFrame(row, height=1, fg_color=BORDER).pack(side="left", fill="x", expand=True)
        lbl(row, "  OR  ", 12, color=MUTED).pack(side="left")
        ctk.CTkFrame(row, height=1, fg_color=BORDER).pack(side="left", fill="x", expand=True)
