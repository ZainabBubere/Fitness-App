from abc import ABC, abstractmethod

class IBookingService(ABC):
    @abstractmethod
    def register_user(self, username, password, package):
        pass

    @abstractmethod
    def login_user(self, username, password):
        pass

    @abstractmethod
    def create_class(self, class_name, max_capacity):
        pass

    @abstractmethod
    def schedule_class(self, class_id, start_time):
        pass

    @abstractmethod
    def cancel_class(self, class_id):
        pass

    @abstractmethod
    def book_class(self, user, class_id):
        pass

    @abstractmethod
    def cancel_booking(self, user, class_id):
        pass
