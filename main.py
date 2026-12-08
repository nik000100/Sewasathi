"""
SEWASATHI - Trusted Hands for Every Home
Entry point.  Run the app with:   python main.py
"""
from data.seed import seed_demo_data
from screens.app_window import App


def main():
    seed_demo_data()      # fills the fake in-memory database with demo users/bookings
    App().mainloop()      # opens the window


if __name__ == "__main__":
    main()
