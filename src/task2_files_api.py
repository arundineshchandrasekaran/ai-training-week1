
import csv
import json
import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("API_KEY")

# --------------------------------
# PART 1: Read employees.csv
# --------------------------------

employees = []

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

# Write employees.json
with open("employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)

# Write high_earners.csv
high_earners = [
    employee for employee in employees
    if employee["salary"] > 50000
]

with open("high_earners.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = employees[0].keys()
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")


# --------------------------------
# PART 2: REST API request
# --------------------------------

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    # Print first 3 users
    for user in users[:3]:
        print(f'{user["id"]} - {user["name"]} - {user["email"]}')

    # Parse nested JSON using get()
    user_details = [
        {
            "id": user.get("id"),
            "name": user.get("name"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        }
        for user in users
    ]

    # Save nested JSON results
    with open("users.json", "w", encoding="utf-8") as file:
        json.dump(user_details, file, indent=4)

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError as error:
    print(f"HTTP Error: {error}")


# --------------------------------
# PART 3: Check 404 error
# --------------------------------

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Connection failed")

except requests.exceptions.HTTPError as error:
    print(f"HTTP Error: {error}")
