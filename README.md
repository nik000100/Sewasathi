# Sewasathi – Trusted Hands for Every Home

Desktop frontend prototype for a home-services marketplace (clients ↔ handymen),
built with **Python + CustomTkinter**.

## Project structure

```
sewasathi/
├── main.py                  ← start here (python main.py)
├── requirements.txt
├── assets/                  ← put logo.png here
├── data/                    ← everything about DATA (no UI code)
│   ├── constants.py         services list, icons, time slots, sidebar menus
│   ├── store.py             fake in-memory database + helper functions
│   └── seed.py              demo users and bookings
├── ui/                      ← reusable UI pieces (no screens)
│   ├── theme.py             colours + fonts
│   ├── widgets.py           buttons, inputs, cards, avatar, logo ...
│   └── components.py        banner, booking card, handyman card, date strip ...
└── screens/                 ← the 12 screens
    ├── app_window.py        main window, switches between screens
    ├── dashboard.py         sidebar + top bar shell for logged-in users
    ├── auth/                Login + Sign Up (client & handyman)
    │   ├── login.py   signup.py   base.py   promo.py
    ├── handyman/            Home, Jobs (job requests)
    │   ├── home.py    jobs.py
    ├── client/              Home, Services (find handymen), booking pop-up
    │   ├── home.py    services.py   booking_dialog.py
    └── shared/              used by both roles
        ├── schedule.py      Schedule / My Bookings
        └── profile.py       Profile + Edit Profile


| edit a screen's layout                  | the matching file in `screens/`     |
| add a new page to the sidebar           | `data/constants.py` + `screens/dashboard.py` (`PAGES`) |

## Next steps
Real database (SQLite), password hashing, OTP login, profile photo upload, chat, reviews.
