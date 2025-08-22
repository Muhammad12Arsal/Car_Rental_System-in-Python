# account_creator.py

import json
from user import User

class AccountCreator:
    def __init__(self, rental_system):
        self.rental_system = rental_system

    def create_account(self, name, username, password):
        users = self.rental_system.load_data('users.json')

        for user_data in users:
            if user_data['username'] == username:
                print("Username already exists. Try a different one.")
                return None

        new_user = User(name, username, password)
        users.append(new_user.to_dict())
        self.rental_system.save_data('users.json', users)
        print(f"Account created successfully for {name} with username '{username}'!")
        return new_user
