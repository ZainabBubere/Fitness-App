from ..interfaces.booking_service import IBookingService
from ..controllers.user_manager import UserManager
from ..controllers.class_scheduler import ClassScheduler
from ..controllers.booking_manager import BookingManager
from ..utils.exceptions import CustomError

class BookingServiceImpl(IBookingService):
    def __init__(self):
        self.user_manager = UserManager()
        self.class_scheduler = ClassScheduler()
        self.booking_manager = BookingManager()

    def register_user(self, username, password, package):
        return self.user_manager.register(username, password, package)

    def login_user(self, username, password):
        return self.user_manager.login(username, password)

    def create_class(self, class_name, max_capacity):
        return self.class_scheduler.create_class(class_name, max_capacity)

    def schedule_class(self, class_id, start_time):
        return self.class_scheduler.schedule_class(class_id, start_time)

    def cancel_class(self, class_id):
        return self.class_scheduler.cancel_class(class_id)

    def book_class(self, user, class_id):
        fitness_class = self.class_scheduler.classes.get(class_id)
        if not fitness_class:
            raise CustomError("Class not found.")
        return self.booking_manager.book_class(user, fitness_class)

    def cancel_booking(self, user, class_id):
        return self.booking_manager.cancel_booking(user, class_id)
