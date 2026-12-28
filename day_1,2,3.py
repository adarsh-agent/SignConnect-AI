
# ==================================================
# SIGNCONNECT AI
# DAY 1: PYTHON FUNDAMENTALS
# ==================================================

print("\n===== DAY 1: PYTHON BASICS =====")

# 1. Variables and Data Types

project_name = "SignConnect AI"
total_signs = 10
accuracy = 95.5
is_project_active = True

print("Project:", project_name)
print("Total signs:", total_signs)
print("Accuracy:", accuracy)
print("Active:", is_project_active)

print(type(project_name))
print(type(total_signs))
print(type(accuracy))
print(type(is_project_active))


# 2. Strings

sign_name = "Hello"

print("Sign name:", sign_name)
print("Uppercase:", sign_name.upper())
print("Lowercase:", sign_name.lower())
print("Length:", len(sign_name))


# 3. Numbers

number1 = 20
number2 = 10

print("Addition:", number1 + number2)
print("Subtraction:", number1 - number2)
print("Multiplication:", number1 * number2)
print("Division:", number1 / number2)


# 4. Boolean

is_hand_detected = True

if is_hand_detected:
    print("Hand detected!")
else:
    print("No hand detected!")


# ==================================================
# DAY 2: PYTHON DATA STRUCTURES
# ==================================================

print("\n===== DAY 2: DATA STRUCTURES =====")

# 1. List

signs = ["Hello", "Thank You", "Yes", "No"]

print("Signs:", signs)
print("First sign:", signs[0])

signs.append("Good Morning")

print("Updated signs:", signs)


# 2. Tuple

sign_coordinates = (100, 200)

print("Coordinates:", sign_coordinates)
print("X:", sign_coordinates[0])
print("Y:", sign_coordinates[1])


# 3. Dictionary

sign_details = {
    "name": "Hello",
    "language": "ISL",
    "label": 1
}

print("Sign details:", sign_details)
print("Name:", sign_details["name"])


# 4. Set

languages = {"English", "Hindi", "Gujarati", "Hindi"}

print("Available languages:", languages)


# 5. If-Else

confidence = 85

if confidence >= 90:
    print("High confidence")
elif confidence >= 70:
    print("Medium confidence")
else:
    print("Low confidence")


# 6. For Loop

for sign in signs:
    print("Available sign:", sign)


# 7. While Loop

count = 1

while count <= 3:
    print("Training attempt:", count)
    count += 1


# 8. Functions

def greet_user(name):
    print("Welcome to SignConnect AI,", name)


greet_user("Student")


def add_numbers(a, b):
    return a + b


result = add_numbers(10, 20)

print("Addition result:", result)


# 9. Exception Handling

try:
    number = int("123")
    print("Number:", number)

except ValueError:
    print("Invalid number")


# ==================================================
# DAY 3: FILES, FOLDERS, MODULES AND CSV
# ==================================================

print("\n===== DAY 3: FILE HANDLING =====")

import os
import csv
from pathlib import Path


# 1. Create folders

base_folder = Path("data")

folders = [
    base_folder / "images",
    base_folder / "videos",
    base_folder / "labels"
]

for folder in folders:
    folder.mkdir(parents=True, exist_ok=True)
    print("Folder created:", folder)


# 2. File handling

text_file = Path("outputs/sign_notes.txt")

text_file.parent.mkdir(parents=True, exist_ok=True)

with open(text_file, "w", encoding="utf-8") as file:
    file.write("SignConnect AI Dataset Notes\n")
    file.write("Learning Indian Sign Language recognition.\n")

print("Text file created!")


# 3. Read file

with open(text_file, "r", encoding="utf-8") as file:
    content = file.read()

print("File content:")
print(content)


# 4. Check file existence

if text_file.exists():
    print("File exists!")
else:
    print("File does not exist!")


# 5. CSV file creation

csv_file = Path("data/labels/sign_labels.csv")

csv_file.parent.mkdir(parents=True, exist_ok=True)

sign_records = [
    ["hello.jpg", "Hello", "signer_01"],
    ["thanks.jpg", "Thank You", "signer_02"],
    ["yes.jpg", "Yes", "signer_01"],
    ["no.jpg", "No", "signer_03"],
    ["welcome.jpg", "Welcome", "signer_02"]
]

with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["image_name", "sign_label", "signer_id"])

    writer.writerows(sign_records)

print("CSV created successfully!")


# 6. Read CSV using DictReader

with open(csv_file, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for record in reader:
        print(record)


# 7. Search sign function

def search_sign(sign_name):

    with open(csv_file, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for record in reader:

            if record["sign_label"].lower() == sign_name.lower():
                return record

    return None


search_result = search_sign("Hello")

print("Search result:", search_result)


# 8. Basic class

class Sign:

    def __init__(self, name, language):
        self.name = name
        self.language = language

    def show_details(self):
        print("Sign:", self.name)
        print("Language:", self.language)


hello_sign = Sign("Hello", "ISL")

hello_sign.show_details()


# 9. Basic module usage

print("Current working directory:", os.getcwd())

print("\nPython fundamentals completed!")
