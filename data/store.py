"""
Fake in-memory "database".

Everything lives in the USERS dict and BOOKINGS list and is lost when the app
closes. When you add a real database (SQLite / MySQL / Firebase), this is the
ONLY file the screens talk to - so you only need to rewrite the functions here.
"""
import datetime as dt
import itertools

from data.constants import TIME_SLOTS

USERS = {}      # phone number -> user dictionary
BOOKINGS = []   # list of booking dictionaries
_booking_ids = itertools.count(1)


def today():
    return dt.date.today()


# ---------------------------------------------------------------- users
def add_user(role, name, phone, password, location, **extra):
    user = dict(role=role, name=name, phone=phone, password=password,
                location=location, since=today().strftime("%b %Y"))
    if role == "handyman":
        user.update(specialization="Plumbing", experience=0, price=500, rating=0.0, reviews=0)
    user.update(extra)
    USERS[phone] = user
    return user


def find_user(phone):
    return USERS.get(phone)


def all_handymen():
    return [u for u in USERS.values() if u["role"] == "handyman"]


def valid_phone(phone):
    """Nepali mobile numbers: 10 digits starting with 97 or 98."""
    return phone.isdigit() and len(phone) == 10 and phone.startswith(("97", "98"))


# ---------------------------------------------------------------- bookings
def add_booking(**kw):
    booking = dict(id=next(_booking_ids), status="Pending")
    booking.update(kw)
    BOOKINGS.append(booking)
    return booking


def bookings_for(user, status=None):
    """All bookings that belong to this user (as client or handyman), sorted by date/time."""
    key = "handyman_phone" if user["role"] == "handyman" else "client_phone"
    items = [b for b in BOOKINGS if b[key] == user["phone"]]
    if status:
        items = [b for b in items if b["status"] == status]
    return sorted(items, key=lambda b: (b["date"], TIME_SLOTS.index(b["time"])))


def is_slot_taken(handyman_phone, date, time, ignore=None):
    """True if the handyman already has a CONFIRMED job at this date and time."""
    return any(b is not ignore and b["handyman_phone"] == handyman_phone
               and b["status"] == "Confirmed" and b["date"] == date and b["time"] == time
               for b in BOOKINGS)
