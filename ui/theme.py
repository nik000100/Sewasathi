"""Colours and fonts. Change them here to re-style the whole app."""
import customtkinter as ctk

ctk.set_appearance_mode("light")

BLUE = "#1D4ED8"
BLUE_DARK = "#1E40AF"
BLUE_LIGHT = "#EAF0FF"
BG = "#F5F7FB"
CARD = "#FFFFFF"
BORDER = "#E3E8F2"
TEXT = "#0F172A"
MUTED = "#64748B"
GREEN = "#16A34A"
GREEN_LIGHT = "#E8F7EE"
ORANGE = "#F97316"
ORANGE_LIGHT = "#FFF1E6"
RED = "#DC2626"
RED_LIGHT = "#FDECEC"
PROMO_BG = "#EEF3FF"

# booking status -> (text colour, background colour)
STATUS_COLORS = {
    "Pending": (ORANGE, ORANGE_LIGHT),
    "Confirmed": (GREEN, GREEN_LIGHT),
    "Completed": (BLUE, BLUE_LIGHT),
    "Declined": (RED, RED_LIGHT),
    "Cancelled": (RED, RED_LIGHT),
}


def F(size=13, weight="normal"):
    """Shortcut for creating a font."""
    return ctk.CTkFont(size=size, weight=weight)
