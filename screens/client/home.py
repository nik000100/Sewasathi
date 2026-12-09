"""Client - Home page (greeting, popular services, top-rated handymen, next booking)."""
import customtkinter as ctk

from data.constants import SERVICE_ICONS, SPECIALIZATIONS
from data.store import all_handymen, today
from screens.client.booking_dialog import open_booking_dialog
from ui.components import (banner, booking_card, grid_cards, handyman_card, section, sponsored_card)
from ui.theme import F, BLUE_LIGHT, TEXT
from ui.widgets import btn, card, empty_state, lbl


def build(shell, page):
    first = shell.user["name"].split()[0]
    mine = shell.my_bookings()
    upcoming = [b for b in mine if b["status"] in ("Pending", "Confirmed") and b["date"] >= today()]

    banner(page, f"Namaste, {first}! 🙏", "What home service do you need today?",
           [(str(len(mine)), "Total bookings"), (str(len(upcoming)), "Upcoming"),
            (str(len(shell.my_bookings("Completed"))), "Completed")])

    # popular services
    s = section(page)
    lbl(s, "Popular Services", 17, "bold", anchor="w").pack(anchor="w", padx=24, pady=(18, 8))
    grid = ctk.CTkFrame(s, fg_color="transparent")
    grid.pack(fill="x", padx=18, pady=(0, 18))
    grid.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="svc")
    for i, name in enumerate(SPECIALIZATIONS):
        ctk.CTkButton(grid, text=f"{SERVICE_ICONS[name]}\n{name}", height=84, corner_radius=14,
                      fg_color=BLUE_LIGHT, hover_color="#D8E3FF", text_color=TEXT, font=F(13, "bold"),
                      command=lambda n=name: shell.open_services(n)
                      ).grid(row=i // 4, column=i % 4, padx=6, pady=6, sticky="ew")

    sponsored_card(page)

    # top rated
    s2 = section(page, fg_color="transparent", border_width=0)
    top = ctk.CTkFrame(s2, fg_color="transparent")
    top.pack(fill="x", pady=(0, 6))
    lbl(top, "Top Rated Handymen", 17, "bold").pack(side="left")
    btn(top, "View All", lambda: shell.open_services("All"), "ghost", width=80, height=30).pack(side="right")
    holder = ctk.CTkFrame(s2, fg_color="transparent")
    holder.pack(fill="x")
    best = sorted(all_handymen(), key=lambda h: -h["rating"])[:3]
    grid_cards(holder, best, lambda p, h: handyman_card(p, h, lambda x: open_booking_dialog(shell, x)), cols=3)

    # next booking
    s3 = section(page, fg_color="transparent", border_width=0)
    lbl(s3, "Your Next Booking", 17, "bold", anchor="w").pack(anchor="w", pady=(0, 6))
    if upcoming:
        booking_card(shell, s3, upcoming[0])
    else:
        e = card(s3)
        e.pack(fill="x")
        empty_state(e, "📅", "No upcoming bookings",
                    "Book a trusted handyman and your appointment will show up here.").pack()
