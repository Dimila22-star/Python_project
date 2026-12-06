'''
Write a program that would authenticate the user then
prompt the user for their year birth to calculate and return their
age. Use regex to validate user inputs and save invalid input in a error log file
'''
import re
from datetime import datetime

email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

password_pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"

year_pattern = r"^(19|20)\d{2}$"


def log_error(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("error_log.txt", "a") as file:
        file.write(f"[{timestamp}] {message}\n")


try:
    while True:
        email = input("Enter email:")
        if re.match(email_pattern, email):
            break
        print("Invalid email")
        log_error(f"Invalid email: {email}")

    attempts = 0
    while attempts < 3:
        password = input("Enter password:")
        if re.match(password_pattern, password):
            print("registration successful!")
            break
        attempts += 1
        print("Invalid password")
        log_error(f"Invalid password attempt ({attempts}/3) for {email}")
    else:
        print("Too many failed attempts")
        log_error(f"Authentication failed: too many failed attempts for {email}")
        exit()

    current_year = datetime.now().year
    while True:
        birth_year = input("Enter year of birth:")
        if re.match(year_pattern, birth_year) and int(birth_year) <= current_year:
            age = current_year - int(birth_year)
            print(f"Your age is {age}")
            break
        print("Invalid year of birth")
        log_error(f"Invalid birth year: {birth_year}")

except Exception as e:
    print("An unexpected error occurred.")
    log_error(f"Runtime error: {e}")