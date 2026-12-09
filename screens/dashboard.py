"""
Dashboard shell used by BOTH roles: sidebar + top bar + the current page.
The actual page contents live in screens/handyman, screens/client and screens/shared.
"""
import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk

from data.constants import NAV_CLIENT, NAV_HANDYMAN
from data.store import bookings_for, today
from screens.client import home as client_home
from screens.client import services as client_services
from screens.handyman import home as handyman_home
from screens.handyman import jobs as handyman_jobs
from screens.shared import profile, schedule
from ui.theme import F, BG, BLUE, BLUE_LIGHT, BORDER, CARD, MUTED, TEXT
from ui.widgets import avatar, btn, card, lbl, logo

# (role, sidebar item) -> function that builds that page
PAGES = {
    ("handyman", "Home"): handyman_home.build,
    ("handyman", "Jobs"): handyman_jobs.build,
    ("handyman", "Schedule"): schedule.build,
    ("handyman", "Profile"): profile.build,
    ("client", "Home"): client_home.build,
    ("client", "Services"): client_services.build,
    ("client", "Schedule"): schedule.build,
    ("client", "Profile"): profile.build,
}


class Dashboard(ctk.CTkFrame):
    def __init__(self, parent, app):
        super().__init__(parent, fg_color=BG)
        self.app = app
        self.user = app.user
        self.is_handyman = self.user["role"] == "handyman"
        self.nav_items = NAV_HANDYMAN if self.is_handyman else NAV_CLIENT

        # state remembered between page refreshes
        self.current = "Home"
        self.sel_date = today()        # Schedule page
        self.job_tab = "Pending"       # Handyman Jobs page
        self.svc_cat = "All"           # Client Services page
        self.svc_query = ""
        self.sidebar_visible = True

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self._build_sidebar()
        self.main = ctk.CTkFrame(self, fg_color=BG, corner_radius=0)
        self.main.grid(row=0, column=1, sticky="nsew")
        self.main.grid_columnconfigure(0, weight=1)
        self.main.grid_rowconfigure(1, weight=1)
        self._build_topbar()
        self.content = ctk.CTkFrame(self.main, fg_color=BG, corner_radius=0)
        self.content.grid(row=1, column=0, sticky="nsew")
        self.nav("Home")

    # ------------------------------------------------------------ helpers for pages
    def my_bookings(self, status=None):
        return bookings_for(self.user, status)

    def jobs_done(self):
        return len(self.my_bookings("Completed"))

    def open_services(self, category):
        """Jump to the client Services page with a category pre-selected."""
        self.svc_cat, self.svc_query = category, ""
        self.nav("Services")

    # ------------------------------------------------------------ navigation
    def nav(self, page):
        self.current = page
        for name, b in self.nav_buttons.items():
            active = name == page
            b.configure(fg_color=BLUE_LIGHT if active else "transparent",
                        text_color=BLUE if active else "#334155")
        for w in self.content.winfo_children():
            w.destroy()
        scroll = ctk.CTkScrollableFrame(self.content, fg_color=BG, corner_radius=0)
        scroll.pack(fill="both", expand=True)
        PAGES[(self.user["role"], page)](self, scroll)

    # ------------------------------------------------------------ layout pieces
    def _build_sidebar(self):
        self.sidebar = ctk.CTkFrame(self, width=240, fg_color=CARD, corner_radius=0,
                                    border_width=1, border_color=BORDER)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        logo(self.sidebar, 0.85).pack(padx=18, pady=(22, 26), anchor="w")
        self.nav_buttons = {}
        for name, icon in self.nav_items:
            b = ctk.CTkButton(self.sidebar, text=f"  {icon}   {name}", anchor="w", height=48,
                              corner_radius=10, font=F(14, "bold"), fg_color="transparent",
                              text_color="#334155", hover_color=BLUE_LIGHT,
                              command=lambda n=name: self.nav(n))
            b.pack(fill="x", padx=14, pady=3)
            self.nav_buttons[name] = b

        help_box = card(self.sidebar, fg_color="#F4F7FF")
        help_box.pack(side="bottom", fill="x", padx=14, pady=16)
        lbl(help_box, "🎧", 26).pack(pady=(12, 0))
        lbl(help_box, "Need Help?", 13, "bold").pack()
        lbl(help_box, "We're here to support you", 11, color=MUTED).pack()
        btn(help_box, "Contact Support", self._contact_support, "outline_blue", height=32,
            font=F(12, "bold")).pack(padx=14, pady=12, fill="x")

    def _build_topbar(self):
        bar = ctk.CTkFrame(self.main, height=70, fg_color=CARD, corner_radius=0,
                           border_width=1, border_color=BORDER)
        bar.grid(row=0, column=0, sticky="ew")
        bar.pack_propagate(False)
        btn(bar, "☰", self._toggle_sidebar, "ghost", width=44, height=40,
            font=F(20), text_color=TEXT).pack(side="left", padx=14)
        self.user_btn = ctk.CTkButton(
            bar, text=f"{self.user['name']}  ▾", fg_color="transparent", hover_color=BLUE_LIGHT,
            text_color=TEXT, font=F(13, "bold"), height=44, command=self._user_menu)
        self.user_btn.pack(side="right", padx=14)
        avatar(bar, self.user["name"], 40).pack(side="right")
        lbl(bar, self.user["role"].capitalize(), 11, color=MUTED).pack(side="right", padx=(0, 4))
        btn(bar, "🔔", self._show_notifications, "ghost", width=44, height=40,
            font=F(18), text_color=TEXT).pack(side="right", padx=8)

    def _toggle_sidebar(self):
        self.sidebar.grid_remove() if self.sidebar_visible else self.sidebar.grid()
        self.sidebar_visible = not self.sidebar_visible

    def _user_menu(self):
        menu = tk.Menu(self, tearoff=0, font=("Segoe UI", 11))
        menu.add_command(label="My Profile", command=lambda: self.nav("Profile"))
        menu.add_separator()
        menu.add_command(label="Log Out", command=self.app.logout)
        menu.tk_popup(self.user_btn.winfo_rootx(), self.user_btn.winfo_rooty() + 46)

    def _contact_support(self):
        messagebox.showinfo("Contact Support",
                            "Sewasathi Support\n\n📞  +977-1-4000000\n✉  support@sewasathi.com.np\n"
                            "🕘  Sunday – Friday, 9:00 AM – 6:00 PM")

    def _show_notifications(self):
        if self.is_handyman:
            n = len(self.my_bookings("Pending"))
            msg = f"You have {n} new job request(s) waiting for your response." if n else "No new notifications."
        else:
            n = len([b for b in self.my_bookings()
                     if b["status"] in ("Pending", "Confirmed") and b["date"] >= today()])
            msg = f"You have {n} upcoming booking(s)." if n else "No new notifications."
        messagebox.showinfo("Notifications", msg)
