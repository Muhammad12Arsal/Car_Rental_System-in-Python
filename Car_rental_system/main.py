from rental_system import RentalSystem
from account_creator import AccountCreator
from admin import Admin
from user import User
import json
import os

# Initialize rental system
rental_system = RentalSystem()

def admin_menu(admin_username):
    admin = Admin(admin_username)

    while True:
        print("\n===== Admin Dashboard =====")
        print("1. Add Car")
        print("2. Remove Car")
        print("3. Recharge User Wallet")
        print("4. View All Cars")
        print("5. View All Users")
        print("6. View Rental History")
        print("7. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            admin.add_car()
        elif choice == "2":
            admin.remove_car()
        elif choice == "3":
            admin.recharge_wallet()
        elif choice == "4":
            admin.view_all_cars()
        elif choice == "5":
            admin.view_all_users()
        elif choice == "6":
            admin.view_rental_history()
        elif choice == "7":
            print("Logging out...\n")
            break
        else:
            print("Invalid choice. Try again.")

def user_menu(user):
    while True:
        print("\n===== User Dashboard =====")
        print("1. View Available Cars")
        print("2. Rent Car")
        print("3. Return Car")
        print("4. View Wallet Balance")
        print("5. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            rental_system.view_available_cars()
        elif choice == "2":
            rental_system.rent_car(user)
        elif choice == "3":
            rental_system.return_car(user)
        elif choice == "4":
            print(f"Current Wallet Balance: Rs. {user.wallet}\n")
        elif choice == "5":
            print("Logging out...\n")
            break
        else:
            print("Invalid choice. Try again.")

def admin_login():
    try:
        username = input("Enter admin username: ")
        password = input("Enter admin password: ")

        if not os.path.exists("admins.json"):
            print("❌ No admin accounts found. Please create one first.\n")
            return

        with open("admins.json", "r") as file:
            admins = json.load(file)

        for admin in admins:
            if admin["username"] == username and admin["password"] == password:
                print(f"✅ Welcome, Admin {username}!\n")
                admin_menu(username)
                return

        print("❌ Invalid admin credentials.\n")
    except Exception as e:
        print(f"⚠️ Error logging in as admin: {e}")

def main():
    while True:
        print("\n==== Car Rental System ====")
        print("1. Admin Login")
        print("2. Create Admin Account")
        print("3. User Login")
        print("4. Create New User Account")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            admin_login()
        elif choice == "2":
            Admin.create_admin_account()
        elif choice == "3":
            username = input("Enter your username: ")
            user = rental_system.get_user_by_username(username)
            if user:
                user_menu(user)
            else:
                print("❌ User not found. Please try again.\n")
        elif choice == "4":
            name = input("Enter your name: ")
            username = input("Choose a username: ")
            password = input("Choose a password: ")
            account_creator = AccountCreator(rental_system)
            user = account_creator.create_account(name, username, password)
            if user:
                rental_system.add_user(user)
                print("✅ Account created successfully! Please login.\n")
        elif choice == "5":
            print("🚗 Thank you for using the Car Rental System. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option.\n")

if __name__ == "__main__":
    main()
