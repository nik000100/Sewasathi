"""Small reusable building blocks: labels, buttons, cards, inputs, logo ..."""
import os

import customtkinter as ctk

from ui.theme import (F, BLUE, BLUE_DARK, BLUE_LIGHT, BORDER, CARD, GREEN, GREEN_LIGHT,
                      MUTED, ORANGE, RED, RED_LIGHT, TEXT)

ASSETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")


def lbl(parent, text, size=13, weight="normal", color=TEXT, **kw):
    """A text label."""
    return ctk.CTkLabel(parent, text=text, font=F(size, weight), text_color=color, **kw)


BUTTON_STYLES = {
    "primary": dict(fg_color=BLUE, hover_color=BLUE_DARK, text_color="white"),
    "outline_blue": dict(fg_color="white", hover_color=BLUE_LIGHT, text_color=BLUE,
                         border_width=1.5, border_color=BLUE),
    "outline_green": dict(fg_color="white", hover_color=GREEN_LIGHT, text_color=GREEN,
                          border_width=1.5, border_color=GREEN),
    "outline_red": dict(fg_color="white", hover_color=RED_LIGHT, text_color=RED,
                        border_width=1.5, border_color=RED),
    "green": dict(fg_color=GREEN, hover_color="#15803D", text_color="white"),
    "danger": dict(fg_color=RED, hover_color="#B91C1C", text_color="white"),
    "ghost": dict(fg_color="transparent", hover_color=BLUE_LIGHT, text_color=BLUE),
}


def btn(parent, text, command=None, style="primary", **kw):
    """A styled button. style = one of BUTTON_STYLES."""
    opts = dict(height=42, corner_radius=10, font=F(13, "bold"))
    opts.update(BUTTON_STYLES[style])
    opts.update(kw)
    return ctk.CTkButton(parent, text=text, command=command, **opts)


def card(parent, **kw):
    """A white rounded box with a thin border."""
    opts = dict(fg_color=CARD, corner_radius=14, border_width=1, border_color=BORDER)
    opts.update(kw)
    return ctk.CTkFrame(parent, **opts)


def entry(parent, placeholder, width=420):
    """A text input box."""
    return ctk.CTkEntry(parent, placeholder_text=placeholder, width=width, height=44,
                        corner_radius=10, fg_color="white", border_color=BORDER,
                        border_width=1, text_color=TEXT, font=F(13))


def dropdown(parent, values, width=420, height=40, **kw):
    """A drop-down list."""
    return ctk.CTkOptionMenu(parent, values=values, width=width, height=height, fg_color=BLUE_LIGHT,
                             button_color=BLUE, button_hover_color=BLUE_DARK, text_color=TEXT,
                             font=F(13), **kw)


class PasswordField(ctk.CTkFrame):
    """Password input with the little 'eye' button to show / hide the text."""

    def __init__(self, parent, placeholder, width=420):
        super().__init__(parent, fg_color="white", corner_radius=10, border_width=1,
                         border_color=BORDER, width=width, height=44)
        self.pack_propagate(False)
        self.hidden = True
        self.entry = ctk.CTkEntry(self, placeholder_text=placeholder, show="•", border_width=0,
                                  fg_color="white", height=40, font=F(13), text_color=TEXT)
        self.entry.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=2)
        ctk.CTkButton(self, text="👁", width=36, height=34, fg_color="white",
                      hover_color=BLUE_LIGHT, text_color=MUTED,
                      command=self.toggle).pack(side="right", padx=4)

    def toggle(self):
        self.hidden = not self.hidden
        self.entry.configure(show="•" if self.hidden else "")

    def get(self):
        return self.entry.get()


def avatar(parent, name, size=56, bg=BLUE_LIGHT, fg=BLUE):
    """Round avatar showing the first letter of the name."""
    f = ctk.CTkFrame(parent, width=size, height=size, corner_radius=size // 2, fg_color=bg)
    ctk.CTkLabel(f, text=(name or "?")[:1].upper(), font=F(int(size * 0.4), "bold"),
                 text_color=fg).place(relx=0.5, rely=0.5, anchor="center")
    return f


def badge(parent, text, fg, bg):
    return ctk.CTkLabel(parent, text=f"  {text}  ", font=F(11, "bold"), text_color=fg,
                        fg_color=bg, corner_radius=10, height=22)


def logo(parent, scale=1.0):
    """Shows assets/logo.png if it exists, otherwise a text logo."""
    f = ctk.CTkFrame(parent, fg_color="transparent")
    path = os.path.join(ASSETS_DIR, "logo.png")
    if os.path.exists(path):
        try:
            from PIL import Image
            img = Image.open(path)
            w = int(190 * scale)
            h = int(w * img.height / img.width)
            ctk.CTkLabel(f, text="", image=ctk.CTkImage(img, size=(w, h))).pack()
            return f
        except Exception:
            pass
    lbl(f, "👷", int(34 * scale)).pack(side="left", padx=(0, 8))
    col = ctk.CTkFrame(f, fg_color="transparent")
    col.pack(side="left")
    lbl(col, "SEWASATHI", int(20 * scale), "bold", BLUE, anchor="w").pack(anchor="w")
    lbl(col, "Trusted Hands for Every Home", int(10 * scale), "bold", ORANGE, anchor="w").pack(anchor="w")
    return f


def empty_state(parent, icon, title, text):
    box = ctk.CTkFrame(parent, fg_color="transparent")
    circle = ctk.CTkFrame(box, width=84, height=84, corner_radius=42, fg_color=BLUE_LIGHT)
    circle.pack(pady=(26, 10))
    ctk.CTkLabel(circle, text=icon, font=F(34)).place(relx=.5, rely=.5, anchor="center")
    lbl(box, title, 16, "bold").pack()
    lbl(box, text, 13, color=MUTED, wraplength=360, justify="center").pack(pady=(4, 26))
    return box
