# ============================================================
# PYTHON LAMBDA FUNCTIONS - COMPLETE STUDY
# ============================================================


# ============================================================
# 1. SIMPLE LAMBDA FUNCTION
# ============================================================

square = lambda x: x * x

print(square(5))  # 25


# ============================================================
# 2. LAMBDA WITH TWO ARGUMENTS
# ============================================================

add = lambda a, b: a + b

print(add(10, 20))  # 30


# ============================================================
# 3. LAMBDA WITH THREE ARGUMENTS
# ============================================================

multiply = lambda a, b, c: a * b * c

print(multiply(2, 3, 4))  # 24


# ============================================================
# 4. LAMBDA WITHOUT ARGUMENTS
# ============================================================

greet = lambda: "Hello Python"

print(greet())  # Hello Python


# ============================================================
# 5. LAMBDA WITH DEFAULT ARGUMENT
# ============================================================

greet = lambda name="Guest": f"Hello {name}"

print(greet())  # Hello Guest
print(greet("Shubham"))  # Hello Shubham


# ============================================================
# 6. LAMBDA WITH *ARGS
# ============================================================

total = lambda *args: sum(args)

print(total(10, 20))  # 30
print(total(10, 20, 30))  # 60


# ============================================================
# 7. LAMBDA WITH **KWARGS
# ============================================================

details = lambda **kwargs: kwargs

print(details(name="Shubham", age=30))

# {'name': 'Shubham', 'age': 30}


# ============================================================
# 8. LAMBDA WITH CONDITIONAL EXPRESSION
# ============================================================

maximum = lambda a, b: a if a > b else b

print(maximum(10, 20))  # 20


# ============================================================
# 9. CHECK EVEN OR ODD
# ============================================================

check = lambda n: "Even" if n % 2 == 0 else "Odd"

print(check(10))  # Even
print(check(7))  # Odd


# ============================================================
# 10. CHECK POSITIVE, NEGATIVE OR ZERO
# ============================================================

check = lambda n: ("Positive" if n > 0 else "Negative" if n < 0 else "Zero")

print(check(10))  # Positive
print(check(-5))  # Negative
print(check(0))  # Zero


# ============================================================
# 11. MAXIMUM OF THREE NUMBERS
# ============================================================

maximum = lambda a, b, c: (a if a >= b and a >= c else b if b >= c else c)

print(maximum(10, 30, 20))  # 30


# ============================================================
# 12. MINIMUM OF THREE NUMBERS
# ============================================================

minimum = lambda a, b, c: (a if a <= b and a <= c else b if b <= c else c)

print(minimum(10, 30, 20))  # 10


# ============================================================
# 13. LAMBDA WITH STRING
# ============================================================

uppercase = lambda s: s.upper()

print(uppercase("python"))  # PYTHON


# ============================================================
# 14. REVERSE STRING
# ============================================================

reverse = lambda s: s[::-1]

print(reverse("Python"))  # nohtyP


# ============================================================
# 15. PALINDROME CHECK
# ============================================================

palindrome = lambda s: s == s[::-1]

print(palindrome("madam"))  # True
print(palindrome("python"))  # False


# ============================================================
# 16. STRING LENGTH
# ============================================================

length = lambda s: len(s)

print(length("Python"))  # 6


# ============================================================
# 17. COUNT VOWELS
# ============================================================

count_vowels = lambda s: sum(1 for ch in s.lower() if ch in "aeiou")

print(count_vowels("Python Programming"))  # 4


# ============================================================
# 18. LAMBDA WITH LIST
# ============================================================

numbers = [10, 20, 30]

get_first = lambda values: values[0]

print(get_first(numbers))  # 10


# ============================================================
# 19. LAMBDA WITH DICTIONARY
# ============================================================

get_name = lambda employee: employee["name"]

employee = {"name": "Shubham", "salary": 75000}

print(get_name(employee))  # Shubham


# ============================================================
# 20. LAMBDA WITH TUPLE
# ============================================================

get_second = lambda values: values[1]

print(get_second((10, 20, 30)))  # 20


# ============================================================
# 21. LAMBDA WITH MAP()
# ============================================================

numbers = [1, 2, 3, 4, 5]

result = list(map(lambda x: x * x, numbers))

print(result)  # [1, 4, 9, 16, 25]


# ============================================================
# 22. MAP() WITH TWO LISTS
# ============================================================

a = [1, 2, 3]
b = [10, 20, 30]

result = list(map(lambda x, y: x + y, a, b))

print(result)  # [11, 22, 33]


# ============================================================
# 23. CONVERT CELSIUS TO FAHRENHEIT
# ============================================================

temperatures = [0, 10, 20, 30]

result = list(map(lambda c: (c * 9 / 5) + 32, temperatures))

print(result)  # [32.0, 50.0, 68.0, 86.0]


# ============================================================
# 24. MAP() WITH STRINGS
# ============================================================

names = ["java", "python", "aws"]

result = list(map(lambda name: name.upper(), names))

print(result)  # ['JAVA', 'PYTHON', 'AWS']


# ============================================================
# 25. FILTER EVEN NUMBERS
# ============================================================

numbers = [1, 2, 3, 4, 5, 6]

result = list(filter(lambda x: x % 2 == 0, numbers))

print(result)  # [2, 4, 6]


# ============================================================
# 26. FILTER ODD NUMBERS
# ============================================================

numbers = [1, 2, 3, 4, 5, 6]

result = list(filter(lambda x: x % 2 != 0, numbers))

print(result)  # [1, 3, 5]


# ============================================================
# 27. FILTER POSITIVE NUMBERS
# ============================================================

numbers = [-10, 20, -30, 40, 0]

result = list(filter(lambda x: x > 0, numbers))

print(result)  # [20, 40]


# ============================================================
# 28. FILTER STRINGS BY LENGTH
# ============================================================

languages = ["Java", "Python", "Go", "JavaScript"]

result = list(filter(lambda language: len(language) > 4, languages))

print(result)  # ['Python', 'JavaScript']


# ============================================================
# 29. SORT NUMBERS USING LAMBDA
# ============================================================

numbers = [30, 10, 50, 20]

result = sorted(numbers, key=lambda x: x)

print(result)  # [10, 20, 30, 50]


# ============================================================
# 30. SORT STRINGS BY LENGTH
# ============================================================

languages = ["Java", "Python", "Go", "JavaScript"]

result = sorted(languages, key=lambda language: len(language))

print(result)

# ['Go', 'Java', 'Python', 'JavaScript']


# ============================================================
# 31. SORT TUPLES BY SECOND ELEMENT
# ============================================================

employees = [("A", 50000), ("B", 75000), ("C", 60000)]

result = sorted(employees, key=lambda employee: employee[1])

print(result)

# [('A', 50000), ('C', 60000), ('B', 75000)]


# ============================================================
# 32. SORT DICTIONARIES BY SALARY
# ============================================================

employees = [
    {"name": "A", "salary": 50000},
    {"name": "B", "salary": 75000},
    {"name": "C", "salary": 60000},
]

result = sorted(employees, key=lambda employee: employee["salary"], reverse=True)

print(result)


# ============================================================
# 33. SORT DICTIONARY ITEMS BY VALUE
# ============================================================

scores = {"Java": 90, "Python": 95, "AWS": 85}

result = sorted(scores.items(), key=lambda item: item[1], reverse=True)

print(result)

# [('Python', 95), ('Java', 90), ('AWS', 85)]


# ============================================================
# 34. SORT BY MULTIPLE CONDITIONS
# ============================================================

employees = [("A", 50000, 30), ("B", 50000, 25), ("C", 75000, 28)]

result = sorted(employees, key=lambda employee: (-employee[1], employee[2]))

print(result)

# [('C', 75000, 28), ('B', 50000, 25), ('A', 50000, 30)]


# ============================================================
# 35. LAMBDA WITH MAX()
# ============================================================

employees = [{"name": "A", "salary": 50000}, {"name": "B", "salary": 75000}]

highest = max(employees, key=lambda employee: employee["salary"])

print(highest)

# {'name': 'B', 'salary': 75000}


# ============================================================
# 36. LAMBDA WITH MIN()
# ============================================================

words = ["Java", "Python", "Go"]

shortest = min(words, key=lambda word: len(word))

print(shortest)  # Go


# ============================================================
# 37. LAMBDA WITH REDUCE()
# ============================================================

from functools import reduce

numbers = [1, 2, 3, 4, 5]

result = reduce(lambda a, b: a + b, numbers)

print(result)  # 15


# ============================================================
# 38. REDUCE TO FIND PRODUCT
# ============================================================

numbers = [1, 2, 3, 4]

result = reduce(lambda a, b: a * b, numbers)

print(result)  # 24


# ============================================================
# 39. REDUCE TO FIND MAXIMUM
# ============================================================

numbers = [10, 50, 20, 40]

result = reduce(lambda a, b: a if a > b else b, numbers)

print(result)  # 50


# ============================================================
# 40. LAMBDA INSIDE FUNCTION
# ============================================================


def multiplier(factor):
    return lambda number: number * factor


double = multiplier(2)
triple = multiplier(3)

print(double(10))  # 20
print(triple(10))  # 30


# ============================================================
# 41. LAMBDA AS FUNCTION ARGUMENT
# ============================================================


def calculate(operation, a, b):
    return operation(a, b)


result = calculate(lambda x, y: x + y, 10, 20)

print(result)  # 30


# ============================================================
# 42. IMMEDIATELY INVOKED LAMBDA
# ============================================================

result = (lambda a, b: a + b)(10, 20)

print(result)  # 30


# ============================================================
# 43. LAMBDA WITH NESTED CONDITION
# ============================================================

grade = lambda marks: (
    "A" if marks >= 90 else "B" if marks >= 75 else "C" if marks >= 60 else "Fail"
)

print(grade(95))  # A
print(grade(80))  # B
print(grade(65))  # C
print(grade(40))  # Fail


# ============================================================
# 44. LAMBDA WITH BOOLEAN CONDITIONS
# ============================================================

eligible = lambda age, salary: age >= 18 and salary >= 25000

print(eligible(25, 50000))  # True
print(eligible(17, 50000))  # False


# ============================================================
# 45. LAMBDA WITH SET
# ============================================================

numbers = [1, 2, 2, 3, 3, 4]

unique = lambda values: list(set(values))

print(sorted(unique(numbers)))  # [1, 2, 3, 4]


# ============================================================
# 46. LAMBDA WITH ZIP()
# ============================================================

names = ["A", "B", "C"]
salaries = [50000, 60000, 70000]

result = list(
    map(lambda pair: {"name": pair[0], "salary": pair[1]}, zip(names, salaries))
)

print(result)


# ============================================================
# 47. LAMBDA WITH ENUMERATE()
# ============================================================

languages = ["Java", "Python", "AWS"]

result = list(map(lambda item: f"{item[0]}: {item[1]}", enumerate(languages, start=1)))

print(result)

# ['1: Java', '2: Python', '3: AWS']


# ============================================================
# 48. LAMBDA WITH CLOSURE
# ============================================================


def power(exponent):
    return lambda base: base**exponent


square = power(2)
cube = power(3)

print(square(5))  # 25
print(cube(5))  # 125


# ============================================================
# 49. LAMBDA WITH DEFAULT CAPTURE
# ============================================================

functions = []

for i in range(3):
    functions.append(lambda i=i: i)

print([func() for func in functions])

# [0, 1, 2]

# Default arguments capture the current value.


# ============================================================
# 50. LAMBDA LATE BINDING PROBLEM
# ============================================================

functions = []

for i in range(3):
    functions.append(lambda: i)

print([func() for func in functions])

# [2, 2, 2]

# Closures capture the variable, not its value.


# ============================================================
# IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. Lambda creates an anonymous function.
# 2. Lambda contains one expression.
# 3. Lambda automatically returns expression result.
# 4. Lambda supports multiple arguments.
# 5. Lambda supports default arguments.
# 6. Lambda supports *args and **kwargs.
# 7. Lambda supports conditional expressions.
# 8. Lambda cannot contain normal statements.
# 9. Lambda works with map().
# 10. Lambda works with filter().
# 11. Lambda works with sorted().
# 12. Lambda works with min() and max().
# 13. Lambda works with reduce().
# 14. Lambda functions are first-class objects.
# 15. Lambda supports closures.
# 16. Lambda expressions can be immediately invoked.
# 17. Lambda can be returned from functions.
# 18. Lambda can be passed as a callback.
# 19. Late binding can affect lambdas in loops.
# 20. Use def for complex or reusable logic.


# ============================================================
# END OF PROGRAM
# ============================================================
