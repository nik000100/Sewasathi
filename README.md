# Sewasathi – Trusted Hands for Every Home

Desktop frontend prototype for a home-services marketplace (clients ↔ handymen),
built with **Python + CustomTkinter**.

## Run it

```bash
pip install -r requirements.txt
python main.py
```

Demo accounts

| Role     | Phone      | Password  |
|----------|------------|-----------|
| Client   | 9800000001 | client123 |
| Handyman | 9810072526 | handy123  |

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
```

### The 12 screens

| Screen   | Client side                    | Handyman side                |
|----------|--------------------------------|------------------------------|
| Login    | `auth/login.py` (Client entry) | `auth/login.py` (Handyman entry) |
| Sign Up  | `auth/signup.py` (role="client")  | `auth/signup.py` (role="handyman") |
| Home     | `client/home.py`               | `handyman/home.py`           |
| Services | `client/services.py`           | `handyman/jobs.py`           |
| Schedule | `shared/schedule.py`           | `shared/schedule.py`         |
| Profile  | `shared/profile.py`            | `shared/profile.py`          |

Login is one screen with two "Create account" buttons; Schedule and Profile are
written once and adapt automatically to the logged-in role.

## Where do I change things?

| I want to…                              | Edit this file                      |
|-----------------------------------------|-------------------------------------|
| change colours / fonts                  | `ui/theme.py`                       |
| add a new service type                  | `data/constants.py`                 |
| change demo data                        | `data/seed.py`                      |
| connect a real database                 | `data/store.py` (screens only call it) |
| edit a screen's layout                  | the matching file in `screens/`     |
| add a new page to the sidebar           | `data/constants.py` + `screens/dashboard.py` (`PAGES`) |

## Next steps
Real database (SQLite), password hashing, OTP login, profile photo upload, chat, reviews.
