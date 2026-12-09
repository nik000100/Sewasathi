"""Schedule page - used by both roles (handyman: My Schedule, client: My Bookings)."""
import customtkinter as ctk

from ui.components import booking_card, date_strip, page_header, section
from ui.theme import BLUE, BLUE_LIGHT, MUTED
from ui.widgets import btn, empty_state, lbl


def build(shell, page):
    handyman = shell.is_handyman
    if handyman:
        page_header(page, "My Schedule", "View and manage your bookings.")
    else:
        page_header(page, "My Bookings", "Track your upcoming and past service bookings.")

    s = section(page)
    holder = ctk.CTkFrame(s, fg_color="transparent")
    holder.pack(fill="x", padx=20, pady=20)
    strip_holder = ctk.CTkFrame(holder, fg_color="transparent")
    strip_holder.pack(fill="x")
    body = ctk.CTkFrame(holder, fg_color="transparent")
    body.pack(fill="x", pady=(16, 0))

    def draw():
        for w in strip_holder.winfo_children() + body.winfo_children():
            w.destroy()
        date_strip(strip_holder, shell.sel_date, pick).pack(anchor="w")

        statuses = ("Confirmed", "Completed") if handyman else ("Pending", "Confirmed", "Completed")
        items = [b for b in shell.my_bookings() if b["date"] == shell.sel_date and b["status"] in statuses]

        row = ctk.CTkFrame(body, fg_color="transparent")
        row.pack(fill="x")
        lbl(row, f"{shell.sel_date:%A, %d %b %Y}", 16, "bold").pack(side="left")
        word = "Job" if handyman else "Booking"
        lbl(row, f"{len(items)} {word}{'s' if len(items) != 1 else ''}", 13, color=MUTED).pack(side="right")

        info = ctk.CTkFrame(body, fg_color=BLUE_LIGHT, corner_radius=10)
        info.pack(fill="x", pady=10)
        lbl(info, f"ⓘ  Showing {'bookings' if handyman else 'your bookings'} for {shell.sel_date:%d %b %Y}",
            12, color=BLUE, anchor="w").pack(anchor="w", padx=14, pady=10)

        if items:
            for b in items:
                booking_card(shell, body, b)
        elif handyman:
            empty_state(body, "📅", "No confirmed jobs this day.", "Your confirmed jobs will appear here.").pack()
        else:
            empty_state(body, "📅", "No bookings on this day.",
                        "Find a handyman and book a service for this date.").pack()
            btn(body, "Browse Services", lambda: shell.open_services("All"), width=180).pack(pady=(0, 20))

    def pick(d):
        shell.sel_date = d
        draw()

    draw()
