# ============================================================
# PYTHON MEMBERSHIP OPERATORS
# ============================================================

# Operators:
# 1. in
# 2. not in
#
# Syntax:
# element in collection
# element not in collection
#
# Returns:
# True or False


# ============================================================
# EXAMPLE 1: MEMBERSHIP IN LIST
# ============================================================

numbers = [10, 20, 30, 40, 50]

print(20 in numbers)  # True
print(60 in numbers)  # False
print(60 not in numbers)  # True


# ============================================================
# EXAMPLE 2: MEMBERSHIP IN TUPLE
# ============================================================

languages = ("Java", "Python", "Go", "Rust")

print("Python" in languages)  # True
print("C++" in languages)  # False
print("Java" not in languages)  # False


# ============================================================
# EXAMPLE 3: MEMBERSHIP IN SET
# ============================================================

unique_ids = {101, 102, 103, 104}

print(102 in unique_ids)  # True
print(999 not in unique_ids)  # True

# Sets are particularly useful for fast membership checks.


# ============================================================
# EXAMPLE 4: MEMBERSHIP IN STRING
# ============================================================

message = "Welcome to Python Programming"

print("Python" in message)  # True
print("Java" in message)  # False
print("python" in message)  # False

# String membership is case-sensitive.


# ============================================================
# EXAMPLE 5: CASE-INSENSITIVE STRING SEARCH
# ============================================================

message = "Welcome To PYTHON Programming"

print("python" in message.lower())  # True
print("JAVA" in message.upper())  # False


# ============================================================
# EXAMPLE 6: MEMBERSHIP IN DICTIONARY
# ============================================================

employee = {"id": 101, "name": "Shubham", "salary": 75000}

print("name" in employee)  # True
print("department" in employee)  # False

# IMPORTANT:
# Dictionary membership checks KEYS by default.

print("Shubham" in employee)  # False
print("Shubham" in employee.values())  # True


# ============================================================
# EXAMPLE 7: CHECK DICTIONARY KEY BEFORE ACCESS
# ============================================================

config = {"host": "localhost", "port": 8080}

if "port" in config:
    print("Port:", config["port"])
else:
    print("Port configuration missing")


# ============================================================
# EXAMPLE 8: CHECK EMPTY COLLECTION
# ============================================================

numbers = []

print(10 in numbers)  # False
print(10 not in numbers)  # True

# An empty collection contains no elements.


# ============================================================
# EXAMPLE 9: NESTED LIST MEMBERSHIP
# ============================================================

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print([1, 2, 3] in matrix)  # True
print(5 in matrix)  # False

# 'in' checks top-level elements.
# It does not automatically search nested lists.

print(any(5 in row for row in matrix))  # True


# ============================================================
# EXAMPLE 10: MEMBERSHIP WITH DIFFERENT DATA TYPES
# ============================================================

values = [10, "10", 20.5, True, None]

print(10 in values)  # True
print("10" in values)  # True
print(None in values)  # True

# Membership in a list normally uses equality comparisons.

print(1 in [True])  # True
print(True == 1)  # True


# ============================================================
# EXAMPLE 11: CHECK USER ROLE
# ============================================================

allowed_roles = {"ADMIN", "MANAGER", "SUPERVISOR"}

user_role = "MANAGER"

if user_role in allowed_roles:
    print("Access Granted")
else:
    print("Access Denied")

# Real-world use:
# Role-based authorization checks.


# ============================================================
# EXAMPLE 12: VALIDATE HTTP STATUS CODE
# ============================================================

success_codes = {200, 201, 202, 204}

status_code = 201

if status_code in success_codes:
    print("Request Successful")
else:
    print("Request Failed")

# Real-world use:
# API response handling.


# ============================================================
# EXAMPLE 13: CHECK FILE EXTENSION
# ============================================================

allowed_extensions = {".jpg", ".png", ".pdf"}

filename = "document.pdf"

from pathlib import Path

extension = Path(filename).suffix.lower()

if extension in allowed_extensions:
    print("Supported File Extension")
else:
    print("Unsupported File Extension")

# NOTE:
# Extension checking alone does not verify file contents.


# ============================================================
# EXAMPLE 14: REMOVE DUPLICATES USING MEMBERSHIP
# ============================================================

numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = []
seen = set()

for number in numbers:
    if number not in seen:
        seen.add(number)
        unique_numbers.append(number)

print(unique_numbers)  # [10, 20, 30, 40]

# Maintains original order.


# ============================================================
# EXAMPLE 15: CHECK BLOCKED USER
# ============================================================

blocked_users = {101, 105, 110}

user_id = 105

if user_id in blocked_users:
    print("User is Blocked")
else:
    print("User is Allowed")


# ============================================================
# EXAMPLE 16: CHECK REQUIRED FIELDS IN API REQUEST
# ============================================================

request_data = {"username": "shubham", "email": "shubham@example.com"}

required_fields = {"username", "email", "password"}

missing_fields = required_fields - request_data.keys()

if missing_fields:
    print("Missing Fields:", sorted(missing_fields))
else:
    print("All Required Fields Present")

# Output:
# Missing Fields: ['password']


# ============================================================
# EXAMPLE 17: MEMBERSHIP IN RANGE
# ============================================================

print(5 in range(1, 10))  # True
print(10 in range(1, 10))  # False

print(4 in range(0, 10, 2))  # True
print(5 in range(0, 10, 2))  # False

# range(start, stop, step)
# The stop value is excluded.


# ============================================================
# EXAMPLE 18: MEMBERSHIP IN GENERATOR
# ============================================================

generator = (x * 2 for x in range(5))

print(4 in generator)  # True
print(2 in generator)  # False

# IMPORTANT:
# Generator membership consumes elements while searching.
#
# Original values:
# 0, 2, 4, 6, 8
#
# After checking 4:
# Remaining values are 6, 8.
#
# Therefore checking 2 afterward returns False.


# ============================================================
# EXAMPLE 19: CHECK COMMON ELEMENTS BETWEEN COLLECTIONS
# ============================================================

backend_skills = {"Java", "Python", "SQL", "Docker"}
required_skills = {"Python", "AWS", "Kubernetes"}

common_skills = backend_skills & required_skills

print(common_skills)  # {'Python'}

print("Python" in backend_skills)  # True


# ============================================================
# EXAMPLE 20: MEMBERSHIP VS IDENTITY VS EQUALITY
# ============================================================

a = [10, 20, 30]
b = [10, 20, 30]
c = a

print(a == b)  # True
print(a is b)  # False
print(a is c)  # True

print(20 in a)  # True
print(50 not in a)  # True

# == checks value equality.
# is checks object identity.
# in checks collection membership.


# ============================================================
# IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. Python supports 'in' and 'not in'.

# 2. Both operators return Boolean values.

# 3. Membership works with lists, tuples, sets,
#    dictionaries, strings, ranges and generators.

# 4. Dictionary membership checks keys by default.

# 5. Use dictionary.values() to check values.

# 6. String membership is case-sensitive.

# 7. Nested collections are not searched recursively.

# 8. Set membership is generally faster than list membership
#    for large collections.

# 9. Generator membership consumes elements.

# 10. Membership and identity are different concepts.

# 11. 'in' can be used with custom classes implementing
#     __contains__().

# 12. Membership in lists generally uses equality comparisons.
