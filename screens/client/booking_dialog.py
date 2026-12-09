"""Client - the pop-up window used to book a handyman."""
import datetime as dt
from tkinter import messagebox

import customtkinter as ctk

from data.constants import TIME_SLOTS
from data.store import add_booking, is_slot_taken, today
from ui.theme import F, BORDER, CARD, MUTED, RED, TEXT
from ui.widgets import avatar, btn, dropdown, entry, lbl


def open_booking_dialog(shell, h):
    dlg = ctk.CTkToplevel(shell)
    dlg.title(f"Book {h['name']}")
    dlg.geometry("480x640")
    dlg.configure(fg_color=CARD)
    dlg.transient(shell.winfo_toplevel())
    dlg.after(200, lambda: dlg.winfo_exists() and dlg.grab_set())

    f = ctk.CTkFrame(dlg, fg_color="transparent")
    f.pack(fill="both", expand=True, padx=28, pady=22)
    row = ctk.CTkFrame(f, fg_color="transparent")
    row.pack(fill="x")
    avatar(row, h["name"], 54).pack(side="left")
    col = ctk.CTkFrame(row, fg_color="transparent")
    col.pack(side="left", padx=12)
    lbl(col, h["name"], 17, "bold", anchor="w").pack(anchor="w")
    lbl(col, f"{h['specialization']} • {h['experience']} yrs • From Rs. {h['price']}", 12,
        color=MUTED, anchor="w").pack(anchor="w")

    dates = {f"{(today() + dt.timedelta(days=i)):%a, %d %b %Y}": today() + dt.timedelta(days=i)
             for i in range(7)}
    lbl(f, "Date", 12, "bold", anchor="w").pack(anchor="w", pady=(18, 2))
    date_menu = dropdown(f, list(dates))
    date_menu.pack()
    lbl(f, "Time", 12, "bold", anchor="w").pack(anchor="w", pady=(12, 2))
    time_menu = dropdown(f, TIME_SLOTS)
    time_menu.pack()
    lbl(f, "Service address", 12, "bold", anchor="w").pack(anchor="w", pady=(12, 2))
    addr = entry(f, "Where should the handyman come?", 420)
    addr.insert(0, shell.user["location"])
    addr.pack()
    lbl(f, "Describe the problem", 12, "bold", anchor="w").pack(anchor="w", pady=(12, 2))
    problem = ctk.CTkTextbox(f, width=420, height=90, fg_color="white", border_width=1,
                             border_color=BORDER, font=F(13), text_color=TEXT)
    problem.pack()
    lbl(f, f"Starting price is Rs. {h['price']}. The final price is agreed after the handyman inspects the work.",
        11, color=MUTED, wraplength=420, justify="left", anchor="w").pack(anchor="w", pady=(8, 0))
    err = lbl(f, "", 12, color=RED, anchor="w")
    err.pack(anchor="w")

    def confirm():
        desc, address = problem.get("1.0", "end").strip(), addr.get().strip()
        if len(desc) < 8:
            err.configure(text="Please describe the problem (at least a few words).")
            return
        if not address:
            err.configure(text="Please enter the service address.")
            return
        d, t = dates[date_menu.get()], time_menu.get()
        if is_slot_taken(h["phone"], d, t):
            err.configure(text="This handyman is already booked at that time. Please pick another slot.")
            return
        add_booking(client_name=shell.user["name"], client_phone=shell.user["phone"],
                    handyman_name=h["name"], handyman_phone=h["phone"], service=h["specialization"],
                    problem=desc, date=d, time=t, address=address, price=h["price"])
        dlg.destroy()
        messagebox.showinfo("Request sent",
                            f"Your request was sent to {h['name']} for {d:%d %b} at {t}.\n"
                            "You'll see it as 'Pending' until the handyman accepts.")
        shell.sel_date = d
        shell.nav("Schedule")

    btn(f, "Confirm Booking", confirm, width=420, height=46).pack(pady=(10, 4))
    btn(f, "Cancel", dlg.destroy, "ghost", width=420, height=34).pack()
