import json
import os
from car import Car
from user import User

class Admin:
    def __init__(self, username):
        self.username = username

    @staticmethod
    def create_admin_account():
        try:
            username = input("Enter new admin username: ")
            password = input("Enter password: ")

            if not os.path.exists("admins.json"):
                with open("admins.json", "w") as f:
                    json.dump([], f)

            with open("admins.json", "r") as file:
                admins = json.load(file)

            for admin in admins:
                if admin["username"] == username:
                    print("❌ Admin username already exists!")
                    return

            admins.append({
                "username": username,
                "password": password
            })

            with open("admins.json", "w") as file:
                json.dump(admins, file, indent=4)

            print("✅ New admin account created successfully!\n")
        except Exception as e:
            print(f"⚠️ Error creating admin: {e}")

    @staticmethod
    def view_all_admins():
        try:
            if not os.path.exists("admins.json"):
                print("No admin data found.\n")
                return

            with open("admins.json", "r") as file:
                admins = json.load(file)

            print("\n🛡️ All Admins:")
            for admin in admins:
                print(f"Username: {admin['username']}")
            print()
        except Exception as e:
            print(f"⚠️ Error viewing admins: {e}")

    def add_car(self):
        try:
            car_id = input("Enter car ID: ")
            model = input("Enter model: ")
            brand = input("Enter brand: ")
            rent_per_day = float(input("Enter rent per day: "))
            is_available = True

            new_car = {
                "car_id": car_id,
                "model": model,
                "brand": brand,
                "rent_per_day": rent_per_day,
                "is_available": is_available
            }

            if not os.path.exists("cars.json"):
                with open("cars.json", "w") as f:
                    json.dump([], f)

            with open("cars.json", "r") as file:
                cars = json.load(file)

            cars.append(new_car)

            with open("cars.json", "w") as file:
                json.dump(cars, file, indent=4)

            print("✅ Car added successfully!\n")
        except Exception as e:
            print(f"⚠️ Error adding car: {e}")

    def remove_car(self):
        try:
            car_id = input("Enter the ID of the car to remove: ")
            with open("cars.json", "r") as file:
                cars = json.load(file)

            updated_cars = [car for car in cars if car["car_id"] != car_id]

            if len(updated_cars) == len(cars):
                print("❌ Car not found.")
            else:
                with open("cars.json", "w") as file:
                    json.dump(updated_cars, file, indent=4)
                print("✅ Car removed successfully.\n")
        except Exception as e:
            print(f"⚠️ Error removing car: {e}")

    def recharge_wallet(self):
        try:
            username = input("Enter the username of the user to recharge: ")
            amount = float(input("Enter amount to add: "))

            with open("users.json", "r") as file:
                users = json.load(file)

            user_found = False
            for user in users:
                if user["username"] == username:
                    user["wallet"] += amount
                    user_found = True
                    break

            if user_found:
                with open("users.json", "w") as file:
                    json.dump(users, file, indent=4)
                print("✅ Wallet recharged successfully!\n")
            else:
                print("❌ User not found.\n")
        except Exception as e:
            print(f"⚠️ Error recharging wallet: {e}")

    def view_all_cars(self):
        try:
            if not os.path.exists("cars.json"):
                print("No car data found.\n")
                return

            with open("cars.json", "r") as file:
                cars = json.load(file)

            print("\n🚗 All Cars:")
            for car in cars:
                print(f"{car.car_id}: {car.brand} {car.model} - Rent: {car.rent} - Available: {car.is_available}")

                # print(f"ID: {car['car_id']}, Model: {car['model']}, Brand: {car['brand']}, Rent/Day: {car['rent_per_day']}, Available: {car['is_available']}")
            print()
        except Exception as e:
            print(f"⚠️ Error viewing cars: {e}")

    def view_all_users(self):
        try:
            if not os.path.exists("users.json"):
                print("No user data found.\n")
                return

            with open("users.json", "r") as file:
                users = json.load(file)

            print("\n👤 All Users:")
            for user in users:
                print(f"Username: {user['username']}, Name: {user['name']}, Wallet: {user['wallet']}")
            print()
        except Exception as e:
            print(f"⚠️ Error viewing users: {e}")

    def view_rental_history(self):
        try:
            if not os.path.exists("rental_history.json"):
                print("No rental history found.\n")
                return

            with open("rental_history.json", "r") as file:
                history = json.load(file)

            print("\n📜 Rental History:")
            for record in history:
                print(f"{record['username']} rented car {record['car_id']} on {record['rental_date']} (Return: {record['expected_return_date']})")

                # print(f"User: {record['user']}, Car ID: {record['car_id']}, From: {record['start_date']} To: {record['end_date']}, Amount: {record['amount_paid']}, Returned Late: {record.get('returned_late', False)}")
            print()
        except Exception as e:
            print(f"⚠️ Error viewing rental history: {e}")
