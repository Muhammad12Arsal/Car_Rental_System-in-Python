import json
from datetime import datetime, timedelta
from user import User
from car import Car

class RentalSystem:
    def __init__(self):
        self.users_file = 'users.json'
        self.cars_file = 'cars.json'
        self.rental_history_file = 'rental_history.json'

        self.users = [User.from_dict(data) for data in self.load_data(self.users_file)]
        self.cars = [Car.from_dict(data) for data in self.load_data(self.cars_file)]
        self.rental_history = self.load_data(self.rental_history_file)

    def load_data(self, filename):
        try:
            with open(filename, 'r') as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_data(self, filename, data):
        with open(filename, 'w') as file:
            json.dump(data, file, indent=4)

    def get_user_by_username(self, username):
        for user in self.users:
            if user.username == username:
                return user
        return None

    def get_car_by_id(self, car_id):
        for car in self.cars:
            if car.car_id == car_id:
                return car
        return None

    def add_user(self, user):
        self.users.append(user)
        self.save_data(self.users_file, [u.to_dict() for u in self.users])

    def add_car(self, car):
        self.cars.append(car)
        self.save_data(self.cars_file, [c.to_dict() for c in self.cars])

    def remove_car(self, car_id):
        car = self.get_car_by_id(car_id)
        if car:
            self.cars.remove(car)
            self.save_data(self.cars_file, [c.to_dict() for c in self.cars])
            return True
        return False

    def view_available_cars(self):
        print("\nAvailable Cars:")
        available = False
        for car in self.cars:
            if car.is_available:
                available = True
                print(f"{car.car_id}: {car.brand} - {car.model} - Rs. {car.price_per_day}/day")
        if not available:
            print("No cars available right now.")

    def rent_car(self, user):
        self.view_available_cars()
        car_id = input("Enter Car ID to rent: ")
        car = self.get_car_by_id(car_id)
        if not car:
            print("Car not found.")
            return

        if not car.is_available:
            print("Car is already rented.")
            return

        try:
            days = int(input("Enter number of rental days: "))
        except ValueError:
            print("Invalid number of days.")
            return

        total_rent = car.price_per_day * days
        if user.wallet < total_rent:
            print(f"Insufficient balance. You need Rs. {total_rent}, but have Rs. {user.wallet}.")
            return

        user.wallet -= total_rent
        car.is_available = False
        rental_date = datetime.now().strftime('%Y-%m-%d')
        return_date = (datetime.now() + timedelta(days=days)).strftime('%Y-%m-%d')

        self.rental_history.append({
            "username": user.username,
            "car_id": car.car_id,
            "rent": car.price_per_day,
            "rental_date": rental_date,
            "expected_return_date": return_date
        })

        self.save_data(self.users_file, [u.to_dict() for u in self.users])
        self.save_data(self.cars_file, [c.to_dict() for c in self.cars])
        self.save_data(self.rental_history_file, self.rental_history)

        print(f"Car {car.brand} {car.model} rented successfully!")

    def return_car(self, user):
        car_id = input("Enter Car ID to return: ")
        car = self.get_car_by_id(car_id)
        if not car:
            print("Car not found.")
            return

        # Find rental record
        record = None
        for r in self.rental_history:
            if r['username'] == user.username and r['car_id'] == car_id:
                record = r
                break

        if not record:
            print("Rental record not found.")
            return

        expected_return_date = datetime.strptime(record['expected_return_date'], '%Y-%m-%d')
        actual_return_date = datetime.now()

        penalty = 0
        if actual_return_date > expected_return_date:
            penalty = 0.2 * record['rent']
            user.wallet -= penalty
            print(f"Returned late. 20% penalty applied: Rs. {penalty}")

        car.is_available = True

        # Remove the rental record as returned
        self.rental_history.remove(record)

        self.save_data(self.users_file, [u.to_dict() for u in self.users])
        self.save_data(self.cars_file, [c.to_dict() for c in self.cars])
        self.save_data(self.rental_history_file, self.rental_history)

        print("Car returned successfully.")

    def recharge_user_wallet(self, username, amount):
        user = self.get_user_by_username(username)
        if user:
            user.wallet += amount
            self.save_data(self.users_file, [u.to_dict() for u in self.users])
            print(f"Recharged Rs. {amount} to {username}'s wallet.")
        else:
            print("User not found.")

    def get_all_users(self):
        return self.users

    def get_all_cars(self):
        return self.cars

    def get_rental_history(self):
        return self.rental_history
