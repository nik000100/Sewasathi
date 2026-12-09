"""Client - Services page: search + category chips + list of handymen."""
import customtkinter as ctk

from data.constants import SPECIALIZATIONS
from data.store import all_handymen
from screens.client.booking_dialog import open_booking_dialog
from ui.components import grid_cards, handyman_card, page_header
from ui.theme import F, BLUE, BLUE_LIGHT, BORDER, TEXT
from ui.widgets import card, empty_state, entry


def build(shell, page):
    page_header(page, "Find a Handyman", "Browse verified professionals and book in minutes.")
    search = entry(page, "🔍   Search by name, service or area", width=520)
    search.pack(anchor="w", padx=28, pady=(0, 10))
    if shell.svc_query:
        search.insert(0, shell.svc_query)

    chips = ctk.CTkFrame(page, fg_color="transparent")
    chips.pack(fill="x", padx=28, pady=(0, 10))
    holder = ctk.CTkFrame(page, fg_color="transparent")
    holder.pack(fill="x", padx=22, pady=(0, 24))
    chip_buttons = {}

    def book(h):
        open_booking_dialog(shell, h)

    def refresh_chips():
        for name, b in chip_buttons.items():
            on = name == shell.svc_cat
            b.configure(fg_color=BLUE if on else "white", text_color="white" if on else TEXT)

    def render(*_):
        shell.svc_query = search.get().strip().lower()
        for w in holder.winfo_children():
            w.destroy()
        items = [h for h in all_handymen()
                 if (shell.svc_cat == "All" or h["specialization"] == shell.svc_cat)
                 and (not shell.svc_query
                      or shell.svc_query in (h["name"] + h["specialization"] + h["location"]).lower())]
        items.sort(key=lambda h: -h["rating"])
        if items:
            grid_cards(holder, items, lambda p, h: handyman_card(p, h, book), cols=2)
        else:
            box = card(holder)
            box.pack(fill="x", padx=6)
            empty_state(box, "🔍", "No handymen found", "Try a different service or search term.").pack()

    def pick(name):
        shell.svc_cat = name
        refresh_chips()
        render()

    for name in ["All"] + SPECIALIZATIONS:
        b = ctk.CTkButton(chips, text=name, height=34, corner_radius=17, font=F(12, "bold"),
                          border_width=1, border_color=BORDER, hover_color=BLUE_LIGHT,
                          command=lambda n=name: pick(n))
        b.pack(side="left", padx=(0, 6), pady=2)
        chip_buttons[name] = b

    search.bind("<KeyRelease>", render)
    refresh_chips()
    render()
