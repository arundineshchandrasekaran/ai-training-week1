
import csv


# 1. Function with default arguments, *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result


print("Bonus:", bonus(50000, 0.1, 500, 1000, cap=6000))


# 2. Custom exception
class InvalidSalaryError(Exception):
    pass


# 3. Employee class
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"


# 4. Manager inherits from Employee
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"Manager: {self.name}, Salary: {self.salary}, "
            f"Team Size: {self.team_size}"
        )


employee = Employee("Arun", 30000)
manager = Manager("Priya", 45000, 5)

print(employee.get_details())
print("Annual salary:", employee.annual_salary())
print(manager.get_details())


# 5. Handle invalid salary
try:
    invalid_employee = Employee("Test", -500)
except InvalidSalaryError as error:
    print("Error:", error)
finally:
    print("Transaction finished")


# 6. Read employees.csv
with open("employees.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    employees = list(reader)

# Convert salary strings to integers
for person in employees:
    person["salary"] = int(person["salary"])


# 7. List comprehension: salary above 50000
high_salary_names = [
    person["name"]
    for person in employees
    if person["salary"] > 50000
]

print("Above 50000:", high_salary_names)


# 8. Map and lambda: add 10% raise
raised_salaries = list(
    map(lambda person: person["salary"] * 1.10, employees)
)

print("Salaries after 10% raise:", raised_salaries)


# 9. Filter: Chennai employees
chennai_employees = list(
    filter(lambda person: person["city"] == "Chennai", employees)
)

print("Chennai:", [person["name"] for person in chennai_employees])


# 10. For loop with continue and break
print("Loop demonstration:")

for person in employees:
    salary = person["salary"]

    if salary == 0:
        continue

    if salary > 85000:
        print("Stopping at:", person["name"])
        break

    print(person["name"], salary)
