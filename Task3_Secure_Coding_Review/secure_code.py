import os
import getpass
import secrets

username = input("Enter username: ")
password = getpass.getpass("Enter password: ")

# Read the demo password from an environment variable
stored_password = os.environ.get("DEMO_PASSWORD")

if stored_password is None:
    print("Demo password is not configured.")
elif username == "admin" and secrets.compare_digest(
    password, stored_password
):
    print("Login successful!")
else:
    print("Invalid username or password.")