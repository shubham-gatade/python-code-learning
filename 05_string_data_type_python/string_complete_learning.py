name = "Python"

print(name)  # Python
print(type(name))  # <class 'str'>

# ============================================================
# PYTHON STRINGS - COMPLETE STUDY
# BEGINNER TO ADVANCED
# ============================================================

import string
import re
from collections import Counter


def section(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


# ============================================================
# 1. STRING CREATION
# ============================================================

section("1. STRING CREATION")

s1 = "Python"
s2 = "Python"
s3 = """Python Programming"""
s4 = """Python Programming"""

print(s1)
print(s2)
print(s3)
print(s4)


# ============================================================
# 2. MULTILINE STRINGS
# ============================================================

section("2. MULTILINE STRINGS")

message = """Welcome to Python.
We are learning strings.
Python is powerful."""

print(message)


# ============================================================
# 3. STRING DATA TYPE
# ============================================================

section("3. STRING TYPE")

s = "Python"

print(type(s))  # <class 'str'>
print(isinstance(s, str))  # True


# ============================================================
# 4. STRING LENGTH
# ============================================================

section("4. STRING LENGTH")

s = "Python"

print(len(s))  # 6
print(len(""))  # 0


# ============================================================
# 5. POSITIVE INDEXING
# ============================================================

section("5. POSITIVE INDEXING")

s = "Python"

print(s[0])  # P
print(s[1])  # y
print(s[2])  # t
print(s[5])  # n


# ============================================================
# 6. NEGATIVE INDEXING
# ============================================================

section("6. NEGATIVE INDEXING")

s = "Python"

print(s[-1])  # n
print(s[-2])  # o
print(s[-3])  # h
print(s[-6])  # P


# ============================================================
# 7. STRING SLICING
# ============================================================

section("7. STRING SLICING")

s = "PythonProgramming"

print(s[0:6])  # Python
print(s[6:])  # Programming
print(s[:6])  # Python
print(s[:])  # PythonProgramming

# Syntax:
# string[start:stop:step]
#
# Stop index is excluded.


# ============================================================
# 8. SLICING WITH STEP
# ============================================================

section("8. SLICING WITH STEP")

s = "Python"

print(s[::1])  # Python
print(s[::2])  # Pto
print(s[1::2])  # yhn
print(s[::-1])  # nohtyP


# ============================================================
# 9. REVERSE STRING
# ============================================================

section("9. REVERSE STRING")

s = "Python"

reversed_string = s[::-1]

print(reversed_string)  # nohtyP


# ============================================================
# 10. STRING IMMUTABILITY
# ============================================================

section("10. STRING IMMUTABILITY")

s = "Python"

# s[0] = "J"
# TypeError: 'str' object does not support item assignment

s = "J" + s[1:]

print(s)  # Jython

# Strings cannot be modified in place.
# Operations create new string values.


# ============================================================
# 11. STRING CONCATENATION
# ============================================================

section("11. CONCATENATION")

a = "Python"
b = "Programming"

print(a + b)  # PythonProgramming
print(a + " " + b)  # Python Programming


# ============================================================
# 12. STRING REPETITION
# ============================================================

section("12. REPETITION")

s = "Python"

print(s * 3)  # PythonPythonPython
print("-" * 30)


# ============================================================
# 13. STRING MEMBERSHIP
# ============================================================

section("13. MEMBERSHIP")

s = "Python Programming"

print("Python" in s)  # True
print("Java" in s)  # False
print("Java" not in s)  # True


# ============================================================
# 14. STRING COMPARISON
# ============================================================

section("14. STRING COMPARISON")

print("abc" == "abc")  # True
print("abc" != "ABC")  # True
print("abc" < "abd")  # True
print("apple" < "banana")  # True

# Comparison is lexicographical.
# Unicode code-point ordering is used.


# ============================================================
# 15. STRING ITERATION
# ============================================================

section("15. STRING ITERATION")

s = "Python"

for ch in s:
    print(ch)


# ============================================================
# 16. ITERATION WITH INDEX
# ============================================================

section("16. ENUMERATE")

s = "Python"

for index, character in enumerate(s):
    print(index, character)


# ============================================================
# 17. UPPERCASE
# ============================================================

section("17. UPPERCASE")

s = "python programming"

print(s.upper())  # PYTHON PROGRAMMING


# ============================================================
# 18. LOWERCASE
# ============================================================

section("18. LOWERCASE")

s = "PYTHON PROGRAMMING"

print(s.lower())  # python programming


# ============================================================
# 19. CAPITALIZE
# ============================================================

section("19. CAPITALIZE")

s = "python programming"

print(s.capitalize())  # Python programming


# ============================================================
# 20. TITLE CASE
# ============================================================

section("20. TITLE CASE")

s = "python programming language"

print(s.title())  # Python Programming Language


# ============================================================
# 21. SWAPCASE
# ============================================================

section("21. SWAPCASE")

s = "PyThOn"

print(s.swapcase())  # pYtHoN


# ============================================================
# 22. CASEFOLD
# ============================================================

section("22. CASEFOLD")

s = "Straße"

print(s.lower())  # straße
print(s.casefold())  # strasse

# casefold() is useful for caseless text comparisons.


# ============================================================
# 23. STRIP
# ============================================================

section("23. STRIP")

s = "   Python   "

print(s.strip())  # Python
print(s.lstrip())  # Python followed by spaces
print(s.rstrip())  # Leading spaces followed by Python


# ============================================================
# 24. STRIP CUSTOM CHARACTERS
# ============================================================

section("24. CUSTOM STRIP")

s = "###Python###"

print(s.strip("#"))  # Python

# strip(chars) removes matching characters from both ends.
# It does not remove an exact substring.


# ============================================================
# 25. REMOVE PREFIX
# ============================================================

section("25. REMOVE PREFIX")

s = "HelloPython"

print(s.removeprefix("Hello"))  # Python


# ============================================================
# 26. REMOVE SUFFIX
# ============================================================

section("26. REMOVE SUFFIX")

s = "report.pdf"

print(s.removesuffix(".pdf"))  # report


# ============================================================
# 27. FIND SUBSTRING
# ============================================================

section("27. FIND")

s = "Python Programming Python"

print(s.find("Python"))  # 0
print(s.find("Java"))  # -1
print(s.rfind("Python"))  # 19


# ============================================================
# 28. INDEX METHOD
# ============================================================

section("28. INDEX")

s = "Python Programming"

print(s.index("Python"))  # 0

# index() raises ValueError when substring is absent.
# find() returns -1.


# ============================================================
# 29. COUNT OCCURRENCES
# ============================================================

section("29. COUNT")

s = "banana"

print(s.count("a"))  # 3
print(s.count("na"))  # 2


# ============================================================
# 30. REPLACE
# ============================================================

section("30. REPLACE")

s = "Java is good. Java is powerful."

print(s.replace("Java", "Python"))

# Python is good. Python is powerful.


# ============================================================
# 31. REPLACE WITH COUNT
# ============================================================

section("31. REPLACE WITH COUNT")

s = "Java Java Java"

print(s.replace("Java", "Python", 2))

# Python Python Java


# ============================================================
# 32. STARTSWITH
# ============================================================

section("32. STARTSWITH")

s = "PythonProgramming"

print(s.startswith("Python"))  # True
print(s.startswith("Java"))  # False


# ============================================================
# 33. ENDSWITH
# ============================================================

section("33. ENDSWITH")

filename = "report.pdf"

print(filename.endswith(".pdf"))  # True
print(filename.endswith(".txt"))  # False


# ============================================================
# 34. SPLIT
# ============================================================

section("34. SPLIT")

s = "Java Python AWS Docker"

print(s.split())

# ['Java', 'Python', 'AWS', 'Docker']


# ============================================================
# 35. SPLIT WITH SEPARATOR
# ============================================================

section("35. SPLIT WITH SEPARATOR")

s = "Java,Python,AWS,Docker"

print(s.split(","))

# ['Java', 'Python', 'AWS', 'Docker']


# ============================================================
# 36. RSPLIT
# ============================================================

section("36. RSPLIT")

s = "one-two-three-four"

print(s.rsplit("-", 1))

# ['one-two-three', 'four']


# ============================================================
# 37. SPLITLINES
# ============================================================

section("37. SPLITLINES")

s = "Java\nPython\nAWS"

print(s.splitlines())

# ['Java', 'Python', 'AWS']


# ============================================================
# 38. JOIN
# ============================================================

section("38. JOIN")

languages = ["Java", "Python", "AWS"]

print(",".join(languages))  # Java,Python,AWS
print(" | ".join(languages))  # Java | Python | AWS


# ============================================================
# 39. PARTITION
# ============================================================

section("39. PARTITION")

s = "name=Shubham"

print(s.partition("="))

# ('name', '=', 'Shubham')


# ============================================================
# 40. RPArtITION
# ============================================================

section("40. RPARTITION")

s = "one.two.three"

print(s.rpartition("."))

# ('one.two', '.', 'three')


# ============================================================
# 41. ISALPHA
# ============================================================

section("41. ISALPHA")

print("Python".isalpha())  # True
print("Python123".isalpha())  # False


# ============================================================
# 42. ISDIGIT
# ============================================================

section("42. ISDIGIT")

print("12345".isdigit())  # True
print("123a".isdigit())  # False


# ============================================================
# 43. ISDECIMAL
# ============================================================

section("43. ISDECIMAL")

print("123".isdecimal())  # True
print("²".isdecimal())  # False


# ============================================================
# 44. ISNUMERIC
# ============================================================

section("44. ISNUMERIC")

print("123".isnumeric())  # True
print("²".isnumeric())  # True


# ============================================================
# 45. ISALNUM
# ============================================================

section("45. ISALNUM")

print("Python123".isalnum())  # True
print("Python@123".isalnum())  # False


# ============================================================
# 46. ISSPACE
# ============================================================

section("46. ISSPACE")

print("   ".isspace())  # True
print("\n\t".isspace())  # True
print("Python".isspace())  # False


# ============================================================
# 47. ISLOWER
# ============================================================

section("47. ISLOWER")

print("python".islower())  # True
print("Python".islower())  # False


# ============================================================
# 48. ISUPPER
# ============================================================

section("48. ISUPPER")

print("PYTHON".isupper())  # True
print("Python".isupper())  # False


# ============================================================
# 49. ISTITLE
# ============================================================

section("49. ISTITLE")

print("Python Programming".istitle())  # True
print("python Programming".istitle())  # False


# ============================================================
# 50. ISIDENTIFIER
# ============================================================

section("50. ISIDENTIFIER")

print("employee_name".isidentifier())  # True
print("123name".isidentifier())  # False

# isidentifier() checks identifier syntax.
# It does not reject reserved keywords.


# ============================================================
# 51. CENTER
# ============================================================

section("51. CENTER")

s = "Python"

print(s.center(20, "*"))

# *******Python*******


# ============================================================
# 52. LJUST AND RJUST
# ============================================================

section("52. JUSTIFICATION")

s = "Python"

print(s.ljust(10, "-"))  # Python----
print(s.rjust(10, "-"))  # ----Python


# ============================================================
# 53. ZFILL
# ============================================================

section("53. ZFILL")

print("25".zfill(5))  # 00025
print("-25".zfill(5))  # -0025


# ============================================================
# 54. STRING FORMATTING
# ============================================================

section("54. STRING FORMATTING")

name = "Shubham"
age = 30

print("Name: {}, Age: {}".format(name, age))

print("Name: {0}, Age: {1}".format(name, age))

print("Name: {name}, Age: {age}".format(name=name, age=age))


# ============================================================
# 55. F-STRINGS
# ============================================================

section("55. F-STRINGS")

name = "Shubham"
salary = 75000.567

print(f"Employee: {name}")
print(f"Salary: {salary:.2f}")

# Recommended for readable string formatting.


# ============================================================
# 56. ESCAPE CHARACTERS
# ============================================================

section("56. ESCAPE CHARACTERS")

print("Hello\nPython")
print("Hello\tPython")
print('He said "Hello"')
print("C:\\Users\\Python")


# ============================================================
# 57. RAW STRINGS
# ============================================================

section("57. RAW STRINGS")

path = r"C:\Users\Python\Documents"

print(path)

# Raw strings are useful for regular expressions
# and Windows-style paths.


# ============================================================
# 58. STRING ENCODING
# ============================================================

section("58. STRING ENCODING")

s = "Python"

encoded = s.encode("utf-8")

print(encoded)  # b'Python'
print(type(encoded))  # <class 'bytes'>

decoded = encoded.decode("utf-8")

print(decoded)  # Python


# ============================================================
# 59. CHARACTER FREQUENCY
# ============================================================

section("59. CHARACTER FREQUENCY")

s = "banana"

frequency = Counter(s)

print(frequency)

# Counter({'a': 3, 'n': 2, 'b': 1})


# ============================================================
# 60. PALINDROME CHECK
# ============================================================

section("60. PALINDROME CHECK")

s = "madam"

print(s == s[::-1])  # True


# ============================================================
# END OF PROGRAM
# ============================================================
