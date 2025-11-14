def validate_name(name):
    if not name:
        raise ValueError("Name cannot be empty.")
    if not name.isalpha():
        raise ValueError("Name can only contain letters and spaces.")

def validate_age(age):
    if not age.isdigit():
        raise ValueError("Age must be a positive integer.")
    age = int(age)
    if age <= 0:
        raise ValueError("Age must be a positive integer.")

def validate_email(email):
    if not email:
        raise ValueError("Email cannot be empty.")
    if "@" not in email:
        raise ValueError("Invalid email format.")

name = input("Enter your name: ")
age = input("Enter your age: ")
email = input("Enter your email address: ")

try:
    validate_name(name)
    validate_age(age)
    validate_email(email)
    print("Registration successful!")
    # Further processing or storage of validated data
except ValueError as e:
    print("Validation error:", str(e))