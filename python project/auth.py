from datetime import datetime
from getpass import getpass
from typing import Dict, Optional

from database import load_data, save_data


def register_user() -> Optional[Dict]:
    """Register a new user, ensuring username uniqueness."""
    data = load_data()
    username = input("Choose a username: ").strip()
    if not username:
        print("Username cannot be empty.")
        return None

    if any(u["username"].lower() == username.lower() for u in data["users"]):
        print("Username already exists. Try another.")
        return None

    password = getpass("Choose a password: ").strip()
    if not password:
        print("Password cannot be empty.")
        return None

    user = {
        "username": username,
        "password": password,
        "join_date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    data["users"].append(user)
    save_data(data)
    print(f"User '{username}' registered successfully.")
    return user


def login_user() -> Optional[Dict]:
    """Authenticate a user by username and password."""
    data = load_data()
    username = input("Username: ").strip()
    password = getpass("Password: ").strip()

    for user in data["users"]:
        if user["username"].lower() == username.lower() and user["password"] == password:
            print(f"Welcome back, {user['username']}!")
            return user

    print("Invalid username or password.")
    return None


