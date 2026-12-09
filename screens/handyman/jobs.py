"""Handyman - Jobs page (all job requests, grouped by status tabs)."""
import customtkinter as ctk

from ui.components import booking_card, page_header
from ui.theme import F, BLUE, BLUE_DARK, BLUE_LIGHT, TEXT
from ui.widgets import card, empty_state

EMPTY_TEXT = {
    "Pending": ("No pending job requests.", "You're all caught up! New job requests will appear here."),
    "Confirmed": ("No confirmed jobs.", "Jobs you accept will appear here."),
    "Completed": ("No completed jobs yet.", "Finished jobs will be listed here."),
    "Declined": ("No declined requests.", "Requests you decline will be listed here."),
}


def build(shell, page):
    page_header(page, "Job Requests", "All the latest job requests from customers.")

    holder = ctk.CTkFrame(page, fg_color="transparent")

    def show(tab):
        shell.job_tab = tab
        for w in holder.winfo_children():
            w.destroy()
        items = shell.my_bookings(tab)
        if not items:
            box = card(holder)
            box.pack(fill="x")
            empty_state(box, "📥", *EMPTY_TEXT[tab]).pack()
        for b in items:
            booking_card(shell, holder, b)

    tabs = ctk.CTkSegmentedButton(page, values=list(EMPTY_TEXT), height=38, font=F(13, "bold"),
                                  selected_color=BLUE, selected_hover_color=BLUE_DARK,
                                  unselected_color="white", unselected_hover_color=BLUE_LIGHT,
                                  text_color=TEXT, command=show)
    tabs.set(shell.job_tab)
    tabs.pack(anchor="w", padx=28, pady=(0, 12))
    holder.pack(fill="x", padx=28)
    show(shell.job_tab)
