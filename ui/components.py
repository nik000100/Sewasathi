"""
Bigger reusable page pieces shared by several screens:
page header, banner, sponsored card, date strip, booking card, handyman card ...
"""
import datetime as dt
from tkinter import messagebox

import customtkinter as ctk

from data.constants import SERVICE_ICONS
from data.store import is_slot_taken, today
from ui.theme import (F, BLUE, BLUE_DARK, BLUE_LIGHT, BORDER, GREEN, MUTED, STATUS_COLORS, TEXT)
from ui.widgets import avatar, badge, btn, card, lbl


# ------------------------------------------------------------------ layout helpers
def page_header(parent, title, subtitle):
    h = ctk.CTkFrame(parent, fg_color="transparent")
    h.pack(fill="x", padx=28, pady=(24, 14))
    lbl(h, title, 24, "bold", anchor="w").pack(anchor="w")
    lbl(h, subtitle, 13, color=MUTED, anchor="w").pack(anchor="w")


def section(parent, **kw):
    """A white card section that fills the page width."""
    c = card(parent, **kw)
    c.pack(fill="x", padx=28, pady=(0, 18))
    return c


def greeting():
    hour = dt.datetime.now().hour
    return "Good Morning" if hour < 12 else "Good Afternoon" if hour < 17 else "Good Evening"


def grid_cards(parent, items, builder, cols=2):
    """Place cards in a grid. builder(parent, item) must return the card widget."""
    for c in range(cols):
        parent.grid_columnconfigure(c, weight=1, uniform="cards")
    for i, item in enumerate(items):
        builder(parent, item).grid(row=i // cols, column=i % cols, padx=6, pady=6, sticky="nsew")


# ------------------------------------------------------------------ banner & sponsor
def banner(parent, title, subtitle, stats):
    """Blue welcome banner. stats = [(value, label), ...]"""
    b = ctk.CTkFrame(parent, fg_color=BLUE, corner_radius=18)
    b.pack(fill="x", padx=28, pady=(24, 18))
    lbl(b, title, 24, "bold", "white", anchor="w").pack(anchor="w", padx=28, pady=(24, 0))
    lbl(b, subtitle, 14, color="#DCE6FF", anchor="w").pack(anchor="w", padx=28, pady=(2, 14))
    row = ctk.CTkFrame(b, fg_color="transparent")
    row.pack(anchor="w", padx=28, pady=(0, 24))
    for value, label in stats:
        box = ctk.CTkFrame(row, fg_color="#3E6BDB", corner_radius=14, width=190, height=84)
        box.pack(side="left", padx=(0, 14))
        box.pack_propagate(False)
        lbl(box, value, 22, "bold", "white", anchor="w").pack(anchor="w", padx=18, pady=(12, 0))
        lbl(box, label.upper(), 12, color="#DCE6FF", anchor="w").pack(anchor="w", padx=18)


def sponsored_card(parent):
    s = section(parent, fg_color="#F1F8F4", border_color="#DDEBE2")
    left = ctk.CTkFrame(s, fg_color="transparent")
    left.pack(side="left", padx=26, pady=22)
    badge(left, "SPONSORED", "white", GREEN).pack(anchor="w")
    lbl(left, "Nepal Hardware Hub", 22, "bold", anchor="w").pack(anchor="w", pady=(8, 0))
    lbl(left, "Your one-stop shop for pro-grade tools", 13, color="#334155", anchor="w").pack(anchor="w")
    chips = ctk.CTkFrame(left, fg_color="transparent")
    chips.pack(anchor="w", pady=(14, 0))
    for t in ["Plumbing supplies", "Electrical tools", "Hand tools", "Spare parts"]:
        ctk.CTkButton(chips, text=t, height=34, corner_radius=17, fg_color="#F1F8F4",
                      hover_color="#DDEBE2", border_width=1, border_color="#BFE0CB",
                      text_color="#166534", font=F(12),
                      command=lambda t=t: messagebox.showinfo(
                          "Nepal Hardware Hub", f"{t}\n\nThis would open the partner shop page.")
                      ).pack(side="left", padx=(0, 8))
    lbl(s, "🧰", 80).pack(side="right", padx=40)


# ------------------------------------------------------------------ date strip
def date_strip(parent, selected, on_pick):
    """Row of the next 7 days. on_pick(date) is called when one is clicked."""
    row = ctk.CTkFrame(parent, fg_color="transparent")
    for i in range(7):
        d = today() + dt.timedelta(days=i)
        sel = d == selected
        ctk.CTkButton(row, text=f"{d:%a}\n{d.day}\n{d:%b}", width=88, height=82, corner_radius=12,
                      font=F(13, "bold"), fg_color=BLUE if sel else "white",
                      text_color="white" if sel else TEXT,
                      hover_color=BLUE_DARK if sel else BLUE_LIGHT,
                      border_width=1, border_color=BORDER,
                      command=lambda d=d: on_pick(d)).pack(side="left", padx=4)
    return row


# ------------------------------------------------------------------ booking card
def _refresh(shell):
    shell.nav(shell.current)


def _accept(shell, b):
    if is_slot_taken(b["handyman_phone"], b["date"], b["time"], ignore=b):
        messagebox.showwarning("Time clash", "You already have a confirmed job at this date and time.")
        return
    b["status"] = "Confirmed"
    messagebox.showinfo("Job accepted", f"You accepted the job for {b['client_name']} on "
                                        f"{b['date']:%d %b} at {b['time']}.")
    _refresh(shell)


def _set_status(shell, b, status, question):
    if messagebox.askyesno("Please confirm", question):
        b["status"] = status
        _refresh(shell)


def booking_card(shell, parent, b):
    """One booking / job request. Buttons change depending on role and status."""
    c = card(parent)
    c.pack(fill="x", pady=6)
    c.grid_columnconfigure(1, weight=1)

    icon = ctk.CTkFrame(c, width=54, height=54, corner_radius=27, fg_color=BLUE_LIGHT)
    icon.grid(row=0, column=0, rowspan=2, padx=18, pady=16, sticky="n")
    ctk.CTkLabel(icon, text=SERVICE_ICONS.get(b["service"], "🛠"), font=F(24)).place(relx=.5, rely=.5, anchor="center")

    info = ctk.CTkFrame(c, fg_color="transparent")
    info.grid(row=0, column=1, sticky="w", pady=(14, 0))
    other = b["client_name"] if shell.is_handyman else b["handyman_name"]
    lbl(info, f"{b['service']} • {other}", 15, "bold", anchor="w").pack(anchor="w")
    lbl(info, b["problem"], 12, color="#475569", anchor="w", justify="left", wraplength=470).pack(anchor="w", pady=(2, 4))
    lbl(info, f"📅 {b['date']:%a, %d %b %Y}   🕘 {b['time']}   📍 {b['address']}   💰 From Rs. {b['price']}",
        12, color=MUTED, anchor="w").pack(anchor="w", pady=(0, 14))

    side = ctk.CTkFrame(c, fg_color="transparent")
    side.grid(row=0, column=2, rowspan=2, padx=18, pady=14, sticky="ne")
    fg, bg = STATUS_COLORS[b["status"]]
    badge(side, b["status"], fg, bg).pack(anchor="e", pady=(0, 8))

    if shell.is_handyman and b["status"] == "Pending":
        btn(side, "✔ Accept", lambda: _accept(shell, b), "green", width=110, height=34).pack(pady=3)
        btn(side, "✖ Decline", lambda: _set_status(shell, b, "Declined", "Decline this request?"),
            "outline_red", width=110, height=34).pack(pady=3)
    elif shell.is_handyman and b["status"] == "Confirmed":
        btn(side, "Mark Completed", lambda: _set_status(shell, b, "Completed", "Mark this job as completed?"),
            width=130, height=34).pack(pady=3)
    elif not shell.is_handyman and b["status"] in ("Pending", "Confirmed"):
        btn(side, "Cancel Booking", lambda: _set_status(shell, b, "Cancelled", "Cancel this booking?"),
            "outline_red", width=130, height=34).pack(pady=3)
    return c


# ------------------------------------------------------------------ handyman card
def handyman_card(parent, h, on_book):
    """A handyman listing for the client. on_book(h) is called by the Book Now button."""
    c = card(parent)
    top = ctk.CTkFrame(c, fg_color="transparent")
    top.pack(fill="x", padx=16, pady=(16, 6))
    avatar(top, h["name"], 52).pack(side="left")
    info = ctk.CTkFrame(top, fg_color="transparent")
    info.pack(side="left", padx=12)
    lbl(info, h["name"], 15, "bold", anchor="w").pack(anchor="w")
    lbl(info, f"{SERVICE_ICONS.get(h['specialization'], '🛠')} {h['specialization']}", 12,
        color=BLUE, anchor="w").pack(anchor="w")
    rating = f"⭐ {h['rating']:.1f}  ({h['reviews']})" if h["reviews"] else "🆕 New"
    lbl(top, rating, 12, "bold", "#B45309").pack(side="right", anchor="n")
    lbl(c, f"📍 {h['location']}", 12, color=MUTED, anchor="w").pack(anchor="w", padx=18)
    lbl(c, f"🛠 {h['experience']} years experience", 12, color=MUTED, anchor="w").pack(anchor="w", padx=18, pady=2)
    bottom = ctk.CTkFrame(c, fg_color="transparent")
    bottom.pack(fill="x", padx=16, pady=(8, 16))
    lbl(bottom, f"From Rs. {h['price']}", 14, "bold", anchor="w").pack(side="left")
    btn(bottom, "Book Now", lambda: on_book(h), width=100, height=34).pack(side="right")
    return c
