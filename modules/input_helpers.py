
from modules.data_validator import (
    validate_username,
    validate_number
)


def get_username():
    while True:
        username = input("Instagram username: ").strip().lstrip("@")

        if validate_username(username):
            return username

        print("Invalid username. Please enter a valid username.")


def get_optional_number(prompt):
    while True:
        value = input(prompt).strip()

        if not value:
            return None

        if validate_number(value):
            return int(value)

        print("Enter a valid non-negative number.")


def get_required_text(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty.")
