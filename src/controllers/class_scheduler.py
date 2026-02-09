from datetime import datetime
from ..models.models import Class
from ..utils.exceptions import CustomError

class ClassScheduler:
    def __init__(self):
        self.classes = {}

    def create_class(self, class_name, max_capacity):
        new_class = Class(class_name, max_capacity)
        self.classes[new_class.class_id] = new_class
        print(f"{new_class.name} class created successfully")
        return new_class

    def schedule_class(self, class_id, start_time):
        fitness_class = self.classes.get(class_id)
        if fitness_class:
            fitness_class.schedule_time = datetime.strptime(start_time, '%Y-%m-%d %H:%M')
            print(f"{fitness_class.name} scheduled successfully")
            return
        raise CustomError("Class does not exist.")

    def cancel_class(self, class_id):
        fitness_class = self.classes.get(class_id)
        if fitness_class and fitness_class.is_active:
            fitness_class.is_active = False
            print(f"{fitness_class.name} canceled successfully")
            return
        raise CustomError("Class does not exist or is not active.")
