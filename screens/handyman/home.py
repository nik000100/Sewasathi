"""Handyman - Home page (stats banner, sponsored card, new requests)."""
import customtkinter as ctk

from data.store import today
from ui.components import banner, booking_card, greeting, section, sponsored_card
from ui.theme import BLUE
from ui.widgets import badge, btn, empty_state, lbl


def build(shell, page):
    user = shell.user
    first = user["name"].split()[0]
    new = shell.my_bookings("Pending")
    upcoming = [b for b in shell.my_bookings("Confirmed") if b["date"] >= today()]

    banner(page, f"{greeting()}, {first}! 👋", "Here's your stats.",
           [(str(shell.jobs_done()), "Jobs done"), (f"{user['rating']:.1f} ★", "Rating"),
            (str(len(new)), "New requests"), (str(len(upcoming)), "Upcoming jobs")])
    sponsored_card(page)

    s = section(page)
    top = ctk.CTkFrame(s, fg_color="transparent")
    top.pack(fill="x", padx=24, pady=(18, 6))
    lbl(top, "New Requests For You", 17, "bold").pack(side="left")
    badge(top, f"{len(new)} NEW", "white", BLUE).pack(side="left", padx=10)
    btn(top, "View All", lambda: shell.nav("Jobs"), "ghost", width=80, height=30).pack(side="right")

    body = ctk.CTkFrame(s, fg_color="transparent")
    body.pack(fill="x", padx=18, pady=(0, 14))
    if new:
        for b in new[:3]:
            booking_card(shell, body, b)
    else:
        empty_state(body, "📥", "You're all caught up!",
                    "No new job requests at the moment. New requests will appear here.").pack()
