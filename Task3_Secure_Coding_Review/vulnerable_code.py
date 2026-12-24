# Sample code for secure coding review

username = input("Enter username: ")
password = input("Enter password: ")

# Insecure practice: hardcoded password
if username == "admin" and password == "admin123":
    print("Login successful!")
else:
    print("Invalid username or password.")