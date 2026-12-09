"""Profile page (+ Edit Profile pop-up) - used by both roles."""
import customtkinter as ctk

from data.constants import SPECIALIZATIONS
from ui.components import page_header
from ui.theme import BLUE, BLUE_LIGHT, CARD, MUTED, RED
from ui.widgets import avatar, badge, btn, card, dropdown, entry, lbl


def build(shell, page):
    u = shell.user
    page_header(page, "Handyman Profile" if shell.is_handyman else "My Profile",
                "View and manage your profile information.")
    row = ctk.CTkFrame(page, fg_color="transparent")
    row.pack(fill="x", padx=28)
    row.grid_columnconfigure(1, weight=1)

    # left: avatar card
    left = card(row, width=260)
    left.grid(row=0, column=0, sticky="n", padx=(0, 16))
    avatar(left, u["name"], 110).pack(pady=(26, 10), padx=60)
    lbl(left, u["name"], 16, "bold", wraplength=220).pack()
    lbl(left, u["role"].capitalize(), 12, color=MUTED).pack(pady=(0, 6))
    badge(left, f"Member since {u['since']}", BLUE, BLUE_LIGHT).pack(pady=(0, 26))

    # right: details card
    right = card(row)
    right.grid(row=0, column=1, sticky="nsew")
    top = ctk.CTkFrame(right, fg_color="transparent")
    top.pack(fill="x", padx=24, pady=(18, 6))
    lbl(top, "Profile Details", 16, "bold").pack(side="left")
    btn(top, "Edit Profile", lambda: edit_profile(shell), width=100, height=32).pack(side="right")

    rows = [("👤", "Full Name", u["name"]), ("📞", "Phone Number", u["phone"])]
    if shell.is_handyman:
        rows += [("🛠", "Specialization", u["specialization"]),
                 ("📍", "Location / Service Area", u["location"]),
                 ("🎓", "Experience", f"{u['experience']} years"),
                 ("💰", "Starting Price", f"Rs. {u['price']}"),
                 ("⭐", "Rating", f"{u['rating']:.1f} ★  ({shell.jobs_done()} jobs)")]
    else:
        rows += [("📍", "Address / Location", u["location"]),
                 ("📅", "Total Bookings", str(len(shell.my_bookings()))),
                 ("✅", "Completed Services", str(shell.jobs_done()))]
    for icon, key, value in rows:
        r = ctk.CTkFrame(right, fg_color="transparent")
        r.pack(fill="x", padx=24, pady=7)
        lbl(r, f"{icon}  {key}", 13, color=MUTED, anchor="w", width=210).pack(side="left")
        lbl(r, value, 13, "bold", anchor="w").pack(side="left")
    ctk.CTkFrame(right, height=8, fg_color="transparent").pack()

    btn(page, "✎  Edit Profile", lambda: edit_profile(shell), "green", height=46).pack(fill="x", padx=28, pady=(16, 8))
    btn(page, "⏻  Log Out", shell.app.logout, "danger", height=46).pack(fill="x", padx=28, pady=(0, 24))


def edit_profile(shell):
    u = shell.user
    dlg = ctk.CTkToplevel(shell)
    dlg.title("Edit Profile")
    dlg.geometry("460x520" if shell.is_handyman else "460x330")
    dlg.configure(fg_color=CARD)
    dlg.transient(shell.winfo_toplevel())
    dlg.after(200, lambda: dlg.winfo_exists() and dlg.grab_set())

    f = ctk.CTkFrame(dlg, fg_color="transparent")
    f.pack(fill="both", expand=True, padx=28, pady=22)
    lbl(f, "Edit Profile", 20, "bold", anchor="w").pack(anchor="w", pady=(0, 10))
    fields = {}

    def add(key, label, value):
        lbl(f, label, 12, "bold", anchor="w").pack(anchor="w", pady=(8, 2))
        e = entry(f, label, 400)
        e.insert(0, str(value))
        e.pack()
        fields[key] = e

    add("name", "Full Name", u["name"])
    add("location", "Location / Service Area" if shell.is_handyman else "Address / Location", u["location"])
    spec = None
    if shell.is_handyman:
        lbl(f, "Specialization", 12, "bold", anchor="w").pack(anchor="w", pady=(8, 2))
        spec = dropdown(f, SPECIALIZATIONS, width=400)
        spec.set(u["specialization"])
        spec.pack()
        add("experience", "Experience (years)", u["experience"])
        add("price", "Starting Price (Rs.)", u["price"])
    err = lbl(f, "", 12, color=RED, anchor="w")
    err.pack(anchor="w", pady=(6, 0))

    def save():
        name, loc = fields["name"].get().strip(), fields["location"].get().strip()
        if len(name) < 3 or len(loc) < 3:
            err.configure(text="Name and location cannot be empty.")
            return
        if shell.is_handyman:
            exp, price = fields["experience"].get().strip(), fields["price"].get().strip()
            if not exp.isdigit() or not price.isdigit():
                err.configure(text="Experience and price must be numbers.")
                return
            u.update(experience=int(exp), price=int(price), specialization=spec.get())
        u.update(name=name, location=loc)
        dlg.destroy()
        shell.user_btn.configure(text=f"{u['name']}  ▾")
        shell.nav("Profile")

    btn(f, "Save Changes", save, width=400, height=44).pack(pady=(10, 0))
