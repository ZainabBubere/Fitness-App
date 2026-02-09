import uuid
from datetime import datetime

class User:
    def __init__(self, username, password, package):
        self.user_id = str(uuid.uuid4())
        self.username = username
        self.password = password
        self.package = package
        self.bookings = []

    def book_class(self, booking):
        self.bookings.append(booking)

    def cancel_booking(self, booking):
        if booking in self.bookings:
            self.bookings.remove(booking)

class PlatinumUser(User):
    def __init__(self, username, password):
        super().__init__(username, password, "Platinum")
        self.booking_limit = 10

class GoldUser(User):
    def __init__(self, username, password):
        super().__init__(username, password, "Gold")
        self.booking_limit = 5

class SilverUser(User):
    def __init__(self, username, password):
        super().__init__(username, password, "Silver")
        self.booking_limit = 3

class Class:
    def __init__(self, name, max_capacity):
        self.class_id = str(uuid.uuid4())
        self.name = name
        self.max_capacity = max_capacity
        self.schedule_time = None
        self.current_attendees = []
        self.waitlist = []
        self.is_active = True

    def is_full(self):
        return len(self.current_attendees) >= self.max_capacity

class Booking:
    def __init__(self, user, fitness_class):
        self.booking_id = str(uuid.uuid4())
        self.user = user
        self.fitness_class = fitness_class
        self.booking_time = datetime.now()
