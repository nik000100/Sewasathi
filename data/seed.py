"""Demo data so the app looks realistic on first launch."""
import datetime as dt

from data.store import add_user, add_booking, today


def seed_demo_data():
    # ---------------- handymen ----------------
    add_user("handyman", "Nikita Maharjan", "9810072526", "handy123", "Chapagaun, Godawari-11",
             specialization="Plumbing", experience=2, price=1000, rating=0.0, reviews=0, since="Aug 2024")
    add_user("handyman", "Ramesh Shrestha", "9841000111", "demo123", "Baneshwor, Kathmandu",
             specialization="Electrical", experience=8, price=800, rating=4.8, reviews=126)
    add_user("handyman", "Sunita Tamang", "9851000222", "demo123", "Kalanki, Kathmandu",
             specialization="Painting", experience=5, price=1200, rating=4.6, reviews=64)
    add_user("handyman", "Bikash Thapa", "9803000333", "demo123", "Jawalakhel, Lalitpur",
             specialization="Carpentry", experience=6, price=900, rating=4.7, reviews=88)
    add_user("handyman", "Anil KC", "9818000444", "demo123", "Maitighar, Kathmandu",
             specialization="AC Repair", experience=4, price=1500, rating=4.5, reviews=41)
    add_user("handyman", "Deepak Gurung", "9860000555", "demo123", "Bhaktapur",
             specialization="Appliance Repair", experience=7, price=700, rating=4.9, reviews=152)
    add_user("handyman", "Sarita Rai", "9845000666", "demo123", "Koteshwor, Kathmandu",
             specialization="Cleaning", experience=3, price=600, rating=4.4, reviews=37)
    add_user("handyman", "Prakash Karn", "9812000777", "demo123", "Sanepa, Lalitpur",
             specialization="Plumbing", experience=10, price=900, rating=4.8, reviews=203)

    # ---------------- client ----------------
    add_user("client", "Sita Karki", "9800000001", "client123", "Kupondole, Lalitpur", since="Jan 2025")

    # ---------------- bookings ----------------
    t = today()
    day = lambda n: t + dt.timedelta(days=n)
    nik = dict(handyman_name="Nikita Maharjan", handyman_phone="9810072526", service="Plumbing", price=1000)

    add_booking(client_name="Sita Karki", client_phone="9800000001", **nik,
                problem="Kitchen sink is leaking from the pipe joint.",
                date=day(1), time="10:00 AM", address="Kupondole, Lalitpur")
    add_booking(client_name="Rajan Adhikari", client_phone="9801111222", **nik,
                problem="Bathroom tap is dripping and the water pressure is low.",
                date=day(2), time="02:00 PM", address="Jawalakhel, Lalitpur")
    add_booking(client_name="Mina Bhandari", client_phone="9802222333", **nik,
                problem="Install a new water filter under the kitchen sink.",
                date=day(3), time="11:00 AM", address="Sanepa, Lalitpur")
    add_booking(client_name="Hari Poudel", client_phone="9803333444", **nik,
                problem="Toilet flush tank keeps running.",
                date=t, time="04:00 PM", address="Patan Dhoka, Lalitpur", status="Confirmed")

    # bookings that already belong to the demo client
    add_booking(client_name="Sita Karki", client_phone="9800000001",
                handyman_name="Ramesh Shrestha", handyman_phone="9841000111", service="Electrical",
                problem="Replace two faulty switches in the living room.",
                date=day(2), time="09:00 AM", address="Kupondole, Lalitpur", price=800, status="Confirmed")
    add_booking(client_name="Sita Karki", client_phone="9800000001",
                handyman_name="Sunita Tamang", handyman_phone="9851000222", service="Painting",
                problem="Repaint the bedroom walls (12 x 14 ft).",
                date=day(-5), time="10:00 AM", address="Kupondole, Lalitpur", price=1200, status="Completed")
