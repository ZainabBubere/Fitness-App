import threading
from ..models.models import Booking
from datetime import datetime
from ..utils.exceptions import CustomError

class BookingManager:
    def __init__(self):
        self.locks = {}

    def book_class(self, user, fitness_class):
        if fitness_class.class_id not in self.locks:
            self.locks[fitness_class.class_id] = threading.Lock()

        with self.locks[fitness_class.class_id]:
            if not fitness_class.is_active:
                print("Class is not active.")
                return
            if len(user.bookings) >= user.booking_limit:
                print("Booking limit reached.")
                return
            if user in [b.user for b in fitness_class.current_attendees]:
                print("User already booked this class.")
                return
            if fitness_class.is_full():
                fitness_class.waitlist.append(user)
                print("Class is full. You have been added to the waitlist.")
                return
            else:
                new_booking = Booking(user, fitness_class)
                fitness_class.current_attendees.append(new_booking)
                user.book_class(new_booking)
                print("Booking successful.")
                return

    def cancel_booking(self, user, class_id):
        booking_to_cancel = None
        for booking in user.bookings:
            if booking.fitness_class.class_id == class_id:
                booking_to_cancel = booking
                break

        if not booking_to_cancel:
            raise print("Booking not found.")

        fitness_class = booking_to_cancel.fitness_class
        
        time_to_class = (fitness_class.schedule_time - datetime.now()).total_seconds() / 60
        if time_to_class < 30:
            raise print("Cannot cancel within 30 minutes of class start.")

        with self.locks[fitness_class.class_id]:
            fitness_class.current_attendees.remove(booking_to_cancel)
            user.cancel_booking(booking_to_cancel)
            
            if fitness_class.waitlist:
                waitlisted_user = fitness_class.waitlist.pop(0)
                new_booking = Booking(waitlisted_user, fitness_class)
                fitness_class.current_attendees.append(new_booking)
                waitlisted_user.book_class(new_booking)
                print(f"Slot reallocated to waitlisted user: {waitlisted_user.username}")
            
            print("Booking canceled successfully.")
