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

while True:
    email = input("Enter email:")
    if re.match(email_pattern, email):
        break
    print("Invalid email")
    with open("error_log.txt", "a") as file:
        file.write(f"Invalid email: {email}\n")

attempts = 0
while attempts < 3:
    password = input("Enter password:")
    if re.match(password_pattern, password):
        print("registration successful!")
        break
    attempts += 1
    print("Invalid password")
    with open("error_log.txt", "a") as file:
        file.write(f"Invalid password: {password}\n")
else:
    print("Too many failed attempts")
    exit()

current_year = datetime.now().year
while True:
    birth_year = input("Enter year of birth:")
    if re.match(year_pattern, birth_year) and int(birth_year) <= current_year:
        age = current_year - int(birth_year)
        print(f"Your age is {age}")
        break
    print("Invalid year of birth")
    with open("error_log.txt", "a") as file:
        file.write(f"Invalid birth year: {birth_year}\n")