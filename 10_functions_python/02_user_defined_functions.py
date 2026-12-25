# ============================================================
# PYTHON USER-DEFINED FUNCTIONS - COMPLETE STUDY
# ============================================================


# ============================================================
# 1. SIMPLE FUNCTION
# ============================================================


def greet():
    print("Hello Python")


greet()

# Output:
# Hello Python


# ============================================================
# 2. FUNCTION WITH PARAMETERS
# ============================================================


def add(a, b):
    print(a + b)


add(10, 20)  # 30


# ============================================================
# 3. FUNCTION WITH RETURN VALUE
# ============================================================


def multiply(a, b):
    return a * b


result = multiply(10, 5)

print(result)  # 50


# ============================================================
# 4. FUNCTION WITHOUT RETURN
# ============================================================


def display():
    print("Welcome")


result = display()

# Welcome

print(result)  # None


# ============================================================
# 5. RETURN MULTIPLE VALUES
# ============================================================


def calculate(a, b):
    return a + b, a - b, a * b


result = calculate(10, 5)

print(result)  # (15, 5, 50)
print(type(result))  # <class 'tuple'>


# ============================================================
# 6. UNPACK MULTIPLE RETURN VALUES
# ============================================================


def operations(a, b):
    return a + b, a * b


addition, multiplication = operations(10, 20)

print(addition)  # 30
print(multiplication)  # 200


# ============================================================
# 7. POSITIONAL ARGUMENTS
# ============================================================


def employee(name, salary):
    print("Name:", name)
    print("Salary:", salary)


employee("Shubham", 75000)

# Arguments are matched by position.


# ============================================================
# 8. KEYWORD ARGUMENTS
# ============================================================


def employee(name, salary):
    print(name, salary)


employee(salary=75000, name="Shubham")

# Keyword arguments are matched by parameter name.


# ============================================================
# 9. DEFAULT ARGUMENTS
# ============================================================


def greet(name="Guest"):
    print("Hello", name)


greet()  # Hello Guest
greet("Shubham")  # Hello Shubham


# ============================================================
# 10. VARIABLE-LENGTH POSITIONAL ARGUMENTS (*args)
# ============================================================


def total(*args):
    print(args)
    return sum(args)


print(total(10, 20))  # 30
print(total(10, 20, 30))  # 60
print(total(1, 2, 3, 4, 5))  # 15

# args is a tuple.


# ============================================================
# 11. VARIABLE-LENGTH KEYWORD ARGUMENTS (**kwargs)
# ============================================================


def employee_details(**kwargs):
    print(kwargs)


employee_details(name="Shubham", salary=75000, department="IT")

# kwargs is a dictionary.


# ============================================================
# 12. COMBINING ARGUMENT TYPES
# ============================================================


def display(a, b=20, *args, **kwargs):
    print("a:", a)
    print("b:", b)
    print("args:", args)
    print("kwargs:", kwargs)


display(10, 30, 40, 50, name="Shubham")

# a: 10
# b: 30
# args: (40, 50)
# kwargs: {'name': 'Shubham'}


# ============================================================
# 13. UNPACKING LIST ARGUMENTS
# ============================================================


def add(a, b, c):
    return a + b + c


numbers = [10, 20, 30]

print(add(*numbers))  # 60


# ============================================================
# 14. UNPACKING DICTIONARY ARGUMENTS
# ============================================================


def employee(name, salary):
    print(name, salary)


data = {"name": "Shubham", "salary": 75000}

employee(**data)


# ============================================================
# 15. LOCAL VARIABLES
# ============================================================


def test():
    x = 100
    print(x)


test()  # 100

# x is local to test().
# print(x) outside the function would raise NameError.


# ============================================================
# 16. GLOBAL VARIABLES
# ============================================================

x = 100


def display():
    print(x)


display()  # 100


# ============================================================
# 17. GLOBAL KEYWORD
# ============================================================

x = 100


def modify():
    global x
    x = 200


modify()

print(x)  # 200


# ============================================================
# 18. LOCAL VS GLOBAL VARIABLES
# ============================================================

x = 100


def test():
    x = 200
    print("Local:", x)


test()

print("Global:", x)

# Local: 200
# Global: 100


# ============================================================
# 19. NONLOCAL KEYWORD
# ============================================================


def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20

    inner()
    print(x)


outer()  # 20


# ============================================================
# 20. NESTED FUNCTIONS
# ============================================================


def outer():
    print("Outer Function")

    def inner():
        print("Inner Function")

    inner()


outer()

# Outer Function
# Inner Function


# ============================================================
# 21. FUNCTION AS AN OBJECT
# ============================================================


def greet():
    print("Hello")


another_function = greet

another_function()  # Hello

# Functions are first-class objects in Python.


# ============================================================
# 22. FUNCTION AS ARGUMENT
# ============================================================


def square(x):
    return x * x


def process(function, value):
    return function(value)


print(process(square, 5))  # 25


# ============================================================
# 23. FUNCTION RETURNING FUNCTION
# ============================================================


def outer():
    def inner():
        return "Hello Python"

    return inner


function = outer()

print(function())  # Hello Python


# ============================================================
# 24. LAMBDA FUNCTION
# ============================================================

square = lambda x: x * x

print(square(5))  # 25

# Lambda creates an anonymous function.


# ============================================================
# 25. LAMBDA WITH MULTIPLE ARGUMENTS
# ============================================================

add = lambda a, b: a + b

print(add(10, 20))  # 30


# ============================================================
# 26. FUNCTION WITH MAP()
# ============================================================


def square(x):
    return x * x


numbers = [1, 2, 3, 4]

result = list(map(square, numbers))

print(result)  # [1, 4, 9, 16]


# ============================================================
# 27. FUNCTION WITH FILTER()
# ============================================================


def is_even(x):
    return x % 2 == 0


numbers = [1, 2, 3, 4, 5, 6]

result = list(filter(is_even, numbers))

print(result)  # [2, 4, 6]


# ============================================================
# 28. RECURSIVE FUNCTION
# ============================================================


def factorial(n):
    if n < 0:
        raise ValueError("Factorial requires n >= 0")

    if n == 0:
        return 1

    return n * factorial(n - 1)


print(factorial(5))  # 120


# ============================================================
# 29. FIBONACCI USING RECURSION
# ============================================================


def fibonacci(n):
    if n < 0:
        raise ValueError("n must be nonnegative")

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(6))  # 8

# Basic recursive implementation.
# Not efficient for large n.


# ============================================================
# 30. DOCSTRINGS
# ============================================================


def add(a, b):
    """
    Return the sum of two numbers.

    Parameters:
        a: First number
        b: Second number

    Returns:
        Sum of a and b
    """
    return a + b


print(add(10, 20))  # 30
print(add.__doc__)


# ============================================================
# 31. TYPE HINTS
# ============================================================


def add(a: int, b: int) -> int:
    return a + b


print(add(10, 20))  # 30

# Type hints are not automatically enforced at runtime.


# ============================================================
# 32. KEYWORD-ONLY ARGUMENTS
# ============================================================


def employee(name, *, salary):
    print(name, salary)


employee("Shubham", salary=75000)

# salary must be passed by keyword.


# ============================================================
# 33. POSITIONAL-ONLY ARGUMENTS
# ============================================================


def divide(a, b, /):
    return a / b


print(divide(10, 2))  # 5.0

# a and b must be passed positionally.


# ============================================================
# 34. MUTABLE DEFAULT ARGUMENT PROBLEM
# ============================================================


def add_item(item, items=[]):
    items.append(item)
    return items


print(add_item(10))  # [10]
print(add_item(20))  # [10, 20]

# The default list is shared across calls.
# Avoid mutable default arguments.


# ============================================================
# 35. CORRECT MUTABLE DEFAULT ARGUMENT
# ============================================================


def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items


print(add_item(10))  # [10]
print(add_item(20))  # [20]


# ============================================================
# 36. DECORATOR
# ============================================================


def decorator(func):
    def wrapper():
        print("Before Function")

        func()

        print("After Function")

    return wrapper


@decorator
def greet():
    print("Hello Python")


greet()

# Before Function
# Hello Python
# After Function


# ============================================================
# 37. DECORATOR WITH ARGUMENTS
# ============================================================

from functools import wraps


def decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function Started")

        result = func(*args, **kwargs)

        print("Function Completed")

        return result

    return wrapper


@decorator
def add(a, b):
    return a + b


print(add(10, 20))  # 30


# ============================================================
# 38. GENERATOR FUNCTION
# ============================================================


def generate_numbers():
    yield 10
    yield 20
    yield 30


for number in generate_numbers():
    print(number)

# 10
# 20
# 30


# ============================================================
# 39. GENERATOR WITH NEXT()
# ============================================================


def numbers():
    yield 1
    yield 2
    yield 3


generator = numbers()

print(next(generator))  # 1
print(next(generator))  # 2
print(next(generator))  # 3


# ============================================================
# 40. CLOSURE
# ============================================================


def multiplier(factor):
    def multiply(number):
        return number * factor

    return multiply


double = multiplier(2)
triple = multiplier(3)

print(double(10))  # 20
print(triple(10))  # 30


# ============================================================
# 41. FUNCTION WITH EXCEPTION HANDLING
# ============================================================


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"


print(divide(10, 2))  # 5.0
print(divide(10, 0))  # Cannot divide by zero


# ============================================================
# 42. FUNCTION WITH MULTIPLE RETURN PATHS
# ============================================================


def check_number(number):
    if number > 0:
        return "Positive"

    if number < 0:
        return "Negative"

    return "Zero"


print(check_number(10))  # Positive
print(check_number(-5))  # Negative
print(check_number(0))  # Zero


# ============================================================
# 43. FUNCTION WITH LIST COMPREHENSION
# ============================================================


def get_squares(numbers):
    return [number**2 for number in numbers]


print(get_squares([1, 2, 3, 4]))

# [1, 4, 9, 16]


# ============================================================
# 44. FUNCTION WITH DICTIONARY
# ============================================================


def create_employee(name, salary):
    return {"name": name, "salary": salary}


employee = create_employee("Shubham", 75000)

print(employee)


# ============================================================
# 45. FUNCTION WITH ARBITRARY KEYWORD DATA
# ============================================================


def create_profile(**details):
    return details


profile = create_profile(name="Shubham", role="Developer", experience=6)

print(profile)


# ============================================================
# 46. FUNCTION WITH OPTIONAL PARAMETERS
# ============================================================


def greet(name, message=None):
    if message is None:
        message = "Welcome"

    return f"{message}, {name}"


print(greet("Shubham"))

# Welcome, Shubham


# ============================================================
# 47. FUNCTION WITH VALIDATION
# ============================================================


def calculate_discount(price, discount_percentage):
    if price < 0:
        raise ValueError("Price cannot be negative")

    if not 0 <= discount_percentage <= 100:
        raise ValueError("Discount must be between 0 and 100")

    discount = price * discount_percentage / 100

    return price - discount


print(calculate_discount(1000, 10))  # 900.0


# ============================================================
# 48. FUNCTION WITH SORTED()
# ============================================================


def sort_employees(employees):
    return sorted(employees, key=lambda employee: employee["salary"], reverse=True)


employees = [
    {"name": "A", "salary": 50000},
    {"name": "B", "salary": 75000},
    {"name": "C", "salary": 60000},
]

print(sort_employees(employees))


# ============================================================
# 49. FUNCTION WITH ENUMERATE()
# ============================================================


def display_languages(languages):
    for index, language in enumerate(languages, start=1):
        print(index, language)


display_languages(["Java", "Python", "Go"])


# ============================================================
# 50. FUNCTION WITH ZIP()
# ============================================================


def create_employee_dictionary(names, salaries):
    if len(names) != len(salaries):
        raise ValueError("Names and salaries must have equal lengths")

    return dict(zip(names, salaries))


result = create_employee_dictionary(["A", "B", "C"], [50000, 60000, 70000])

print(result)


# ============================================================
# 51. FUNCTION WITH RECURSIVE SUM
# ============================================================


def recursive_sum(n):
    if n < 0:
        raise ValueError("n must be nonnegative")

    if n == 0:
        return 0

    return n + recursive_sum(n - 1)


print(recursive_sum(5))  # 15


# ============================================================
# 52. FUNCTION WITH PASS
# ============================================================


def future_implementation():
    pass


future_implementation()

# pass is a placeholder statement.


# ============================================================
# 53. FUNCTION WITH ELLIPSIS
# ============================================================


def future_feature(): ...


future_feature()

# Ellipsis can be used as a placeholder expression.


# ============================================================
# 54. FUNCTION WITH RECURSION LIMIT CONCEPT
# ============================================================

import sys

print("Recursion Limit:", sys.getrecursionlimit())

# Python normally raises RecursionError
# when recursion becomes too deep.


# ============================================================
# 55. FUNCTION WITH MEMOIZATION
# ============================================================

from functools import lru_cache


@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 0:
        raise ValueError("n must be nonnegative")

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(30))  # 832040


# ============================================================
# 56. FUNCTION WITH MAIN GUARD
# ============================================================


def main():
    print("Inside main function")


if __name__ == "__main__":
    main()


# ============================================================
# END OF PROGRAM
# ============================================================
