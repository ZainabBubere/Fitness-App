from ..models.models import PlatinumUser, GoldUser, SilverUser
from ..utils.exceptions import CustomError

class UserManager:
    def __init__(self):
        self.users = {}

    def register(self, username, password, package):
        if username in self.users:
            raise CustomError("Username already exists.")
        
        if package == "Platinum":
            new_user = PlatinumUser(username, password)
        elif package == "Gold":
            new_user = GoldUser(username, password)
        elif package == "Silver":
            new_user = SilverUser(username, password)
        else:
            raise CustomError("Invalid package.")

        self.users[username] = new_user
        print(f"{new_user.username} with package {new_user.package} registered.")
        return new_user

    def login(self, username, password):
        user = self.users.get(username)
        if user and user.password == password:
            print(f"{user.username} with package {user.package} logged in.")
            return user
        raise CustomError("User not registered")
