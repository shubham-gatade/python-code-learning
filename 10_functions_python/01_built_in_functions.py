# ============================================================
# PYTHON BUILT-IN FUNCTIONS - COMPLETE STUDY
# ============================================================


# ============================================================
# 1. PRINT()
# ============================================================

print("Hello Python")  # Hello Python
print(10, 20, 30)  # 10 20 30
print(10, 20, 30, sep="-")  # 10-20-30
print("Hello", end=" ")
print("World")  # Hello World


# ============================================================
# 2. INPUT()
# ============================================================

# input() reads user input as a string.

# name = input("Enter Name: ")
# age = int(input("Enter Age: "))
# print(name, age)


# ============================================================
# 3. TYPE CONVERSION
# ============================================================

print(int("100"))  # 100
print(float("10.5"))  # 10.5
print(str(100))  # 100
print(bool(1))  # True
print(bool(0))  # False
print(complex(2, 3))  # (2+3j)


# ============================================================
# 4. COLLECTION CONVERSION
# ============================================================

print(list((10, 20, 30)))  # [10, 20, 30]
print(tuple([10, 20, 30]))  # (10, 20, 30)
print(set([10, 20, 10]))  # {10, 20}
print(dict(a=10, b=20))  # {'a': 10, 'b': 20}

fs = frozenset([10, 20, 30])

print(fs)  # frozenset containing 10, 20, 30


# ============================================================
# 5. LEN()
# ============================================================

print(len("Python"))  # 6
print(len([10, 20, 30]))  # 3
print(len({"a": 10, "b": 20}))  # 2


# ============================================================
# 6. ABS()
# ============================================================

print(abs(-10))  # 10
print(abs(-10.5))  # 10.5
print(abs(3 + 4j))  # 5.0


# ============================================================
# 7. ROUND()
# ============================================================

print(round(10.567, 2))  # 10.57
print(round(10.4))  # 10
print(round(10.6))  # 11

# Python uses ties-to-even rounding.

print(round(2.5))  # 2
print(round(3.5))  # 4


# ============================================================
# 8. POW()
# ============================================================

print(pow(2, 3))  # 8
print(pow(2, 3, 5))  # 3

# pow(2, 3, 5) = (2 ** 3) % 5


# ============================================================
# 9. DIVMOD()
# ============================================================

print(divmod(10, 3))  # (3, 1)
print(divmod(20, 6))  # (3, 2)

# Returns:
# (quotient, remainder)


# ============================================================
# 10. MIN() AND MAX()
# ============================================================

numbers = [10, 50, 20, 40]

print(min(numbers))  # 10
print(max(numbers))  # 50


# ============================================================
# 11. SUM()
# ============================================================

numbers = [10, 20, 30]

print(sum(numbers))  # 60
print(sum(numbers, 100))  # 160


# ============================================================
# 12. SORTED()
# ============================================================

numbers = [40, 10, 30, 20]

print(sorted(numbers))  # [10, 20, 30, 40]
print(sorted(numbers, reverse=True))
# [40, 30, 20, 10]

# sorted() returns a new list.


# ============================================================
# 13. REVERSED()
# ============================================================

numbers = [10, 20, 30]

print(list(reversed(numbers)))  # [30, 20, 10]


# ============================================================
# 14. RANGE()
# ============================================================

print(list(range(5)))  # [0, 1, 2, 3, 4]
print(list(range(1, 6)))  # [1, 2, 3, 4, 5]
print(list(range(1, 10, 2)))  # [1, 3, 5, 7, 9]


# ============================================================
# 15. ENUMERATE()
# ============================================================

languages = ["Java", "Python", "Go"]

for index, language in enumerate(languages):
    print(index, language)

# 0 Java
# 1 Python
# 2 Go


# ============================================================
# 16. ZIP()
# ============================================================

names = ["A", "B", "C"]
ages = [20, 25, 30]

print(list(zip(names, ages)))

# [('A', 20), ('B', 25), ('C', 30)]


# ============================================================
# 17. MAP()
# ============================================================

numbers = [1, 2, 3, 4]

result = map(lambda x: x * x, numbers)

print(list(result))  # [1, 4, 9, 16]


# ============================================================
# 18. FILTER()
# ============================================================

numbers = [1, 2, 3, 4, 5, 6]

result = filter(lambda x: x % 2 == 0, numbers)

print(list(result))  # [2, 4, 6]


# ============================================================
# 19. ALL()
# ============================================================

print(all([True, True, True]))  # True
print(all([True, False, True]))  # False
print(all([]))  # True


# ============================================================
# 20. ANY()
# ============================================================

print(any([False, False, True]))  # True
print(any([False, False]))  # False
print(any([]))  # False


# ============================================================
# 21. TYPE()
# ============================================================

print(type(10))  # <class 'int'>
print(type("Python"))  # <class 'str'>
print(type([10, 20]))  # <class 'list'>


# ============================================================
# 22. ID()
# ============================================================

a = [10, 20]
b = a

print(id(a))
print(id(b))

# Both IDs are equal because a and b reference the same object.


# ============================================================
# 23. ISINSTANCE()
# ============================================================

print(isinstance(10, int))  # True
print(isinstance("Python", str))  # True
print(isinstance(True, int))  # True

# bool is a subclass of int.


# ============================================================
# 24. ISSUBCLASS()
# ============================================================


class Parent:
    pass


class Child(Parent):
    pass


print(issubclass(Child, Parent))  # True
print(issubclass(bool, int))  # True


# ============================================================
# 25. CALLABLE()
# ============================================================


def greet():
    print("Hello")


print(callable(greet))  # True
print(callable(100))  # False


# ============================================================
# 26. GETATTR()
# ============================================================


class Employee:
    name = "Shubham"
    salary = 75000


print(getattr(Employee, "name"))  # Shubham
print(getattr(Employee, "age", 0))  # 0


# ============================================================
# 27. SETATTR()
# ============================================================

e = Employee()

setattr(e, "department", "IT")

print(e.department)  # IT


# ============================================================
# 28. HASATTR()
# ============================================================

print(hasattr(e, "name"))  # True
print(hasattr(e, "age"))  # False


# ============================================================
# 29. DELATTR()
# ============================================================

delattr(e, "department")

print(hasattr(e, "department"))  # False


# ============================================================
# 30. ORD()
# ============================================================

print(ord("A"))  # 65
print(ord("a"))  # 97
print(ord("0"))  # 48


# ============================================================
# 31. CHR()
# ============================================================

print(chr(65))  # A
print(chr(97))  # a
print(chr(48))  # 0


# ============================================================
# 32. BIN()
# ============================================================

print(bin(10))  # 0b1010
print(bin(15))  # 0b1111


# ============================================================
# 33. OCT()
# ============================================================

print(oct(10))  # 0o12
print(oct(8))  # 0o10


# ============================================================
# 34. HEX()
# ============================================================

print(hex(10))  # 0xa
print(hex(255))  # 0xff


# ============================================================
# 35. FORMAT()
# ============================================================

print(format(255, "b"))  # 11111111
print(format(255, "x"))  # ff
print(format(10.567, ".2f"))  # 10.57


# ============================================================
# 36. REPR()
# ============================================================

s = "Hello\nPython"

print(str(s))
print(repr(s))

# repr() produces a representation useful for debugging.


# ============================================================
# 37. ASCII()
# ============================================================

print(ascii("café"))

# Output:
# 'caf\xe9'


# ============================================================
# 38. HASH()
# ============================================================

print(hash("Python"))

# Exact hash values may differ between runs.


# ============================================================
# 39. ITER()
# ============================================================

numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))  # 10
print(next(iterator))  # 20
print(next(iterator))  # 30


# ============================================================
# 40. NEXT() WITH DEFAULT
# ============================================================

iterator = iter([10])

print(next(iterator))  # 10
print(next(iterator, "Finished"))  # Finished


# ============================================================
# 41. SLICE()
# ============================================================

s = "PythonProgramming"

part = slice(0, 6)

print(s[part])  # Python


# ============================================================
# 42. GLOBALS()
# ============================================================

a = 100

print(globals()["a"])  # 100

# globals() returns the global namespace dictionary.


# ============================================================
# 43. LOCALS()
# ============================================================


def display():
    x = 10
    y = 20

    print(locals())


display()

# {'x': 10, 'y': 20}


# ============================================================
# 44. VARS()
# ============================================================


class Student:
    def __init__(self):
        self.name = "Shubham"
        self.age = 25


student = Student()

print(vars(student))

# {'name': 'Shubham', 'age': 25}


# ============================================================
# 45. DIR()
# ============================================================

print("upper" in dir(str))  # True
print("append" in dir(list))  # True

# dir() lists available attribute names.


# ============================================================
# 46. SUPER()
# ============================================================


class Animal:
    def speak(self):
        print("Animal sound")


class Dog(Animal):
    def speak(self):
        super().speak()
        print("Dog barking")


dog = Dog()
dog.speak()

# Animal sound
# Dog barking


# ============================================================
# 47. CLASSMETHOD()
# ============================================================


class Company:
    company_name = "ABC Technologies"

    @classmethod
    def display(cls):
        print(cls.company_name)


Company.display()

# ABC Technologies


# ============================================================
# 48. STATICMETHOD()
# ============================================================


class Calculator:
    @staticmethod
    def add(a, b):
        return a + b


print(Calculator.add(10, 20))  # 30


# ============================================================
# 49. PROPERTY()
# ============================================================


class Product:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):
        return self._price


product = Product(1000)

print(product.price)  # 1000


# ============================================================
# 50. OBJECT()
# ============================================================

obj = object()

print(type(obj))  # <class 'object'>


# ============================================================
# 51. BYTES()
# ============================================================

data = bytes([65, 66, 67])

print(data)  # b'ABC'


# ============================================================
# 52. BYTEARRAY()
# ============================================================

data = bytearray([65, 66, 67])

data[0] = 90

print(data)  # bytearray(b'ZBC')


# ============================================================
# 53. MEMORYVIEW()
# ============================================================

data = bytearray(b"Python")

view = memoryview(data)

print(view[0])  # 80

view[0] = 74

print(data)  # bytearray(b'Jython')


# ============================================================
# 54. OPEN()
# ============================================================

# Uncomment to test file operations.
#
# with open("sample.txt", "w", encoding="utf-8") as file:
#     file.write("Hello Python")
#
# with open("sample.txt", "r", encoding="utf-8") as file:
#     print(file.read())


# ============================================================
# 55. EVAL()
# ============================================================

# eval() evaluates a Python expression.
#
# WARNING:
# Never pass untrusted input to eval().

expression = "10 + 20"

print(eval(expression))  # 30


# ============================================================
# 56. EXEC()
# ============================================================

# exec() executes Python code.
#
# WARNING:
# Never execute untrusted code with exec().

code = "result = 10 + 20"

namespace = {}

exec(code, namespace)

print(namespace["result"])  # 30


# ============================================================
# 57. COMPILE()
# ============================================================

source = "10 + 20"

compiled = compile(source, "<example>", "eval")

print(eval(compiled))  # 30


# ============================================================
# 58. __IMPORT__()
# ============================================================

math_module = __import__("math")

print(math_module.sqrt(25))  # 5.0

# Normally, use:
# import math
#
# For dynamic imports, importlib is usually preferred.


# ============================================================
# 59. BREAKPOINT()
# ============================================================

# Uncomment when debugging:
#
# x = 10
# breakpoint()
# print(x)
#
# breakpoint() invokes the configured debugger.


# ============================================================
# 60. ASYNC ITERATION: AITER() AND ANEXT()
# ============================================================

import asyncio


async def generate_numbers():
    for number in range(3):
        yield number


async def async_example():
    iterator = aiter(generate_numbers())

    print(await anext(iterator))  # 0
    print(await anext(iterator))  # 1
    print(await anext(iterator))  # 2

    print(await anext(iterator, "Done"))  # Done


asyncio.run(async_example())


# ============================================================
# IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. Built-in functions require no import.
# 2. len() returns the number of items.
# 3. type() returns an object's type.
# 4. id() returns an object's identity.
# 5. isinstance() supports inheritance checks.
# 6. issubclass() checks class inheritance.
# 7. sorted() returns a new list.
# 8. reversed() returns a reverse iterator.
# 9. map() transforms iterable elements.
# 10. filter() selects elements.
# 11. zip() combines iterables.
# 12. enumerate() provides indexes and values.
# 13. all([]) returns True.
# 14. any([]) returns False.
# 15. iter() creates an iterator.
# 16. next() retrieves the next item.
# 17. getattr() reads an attribute.
# 18. setattr() sets an attribute.
# 19. hasattr() checks attribute availability.
# 20. delattr() deletes an attribute.
# 21. globals() returns the global namespace.
# 22. locals() returns the local namespace mapping.
# 23. vars() accesses an object's __dict__.
# 24. super() supports method resolution in inheritance.
# 25. classmethod() receives the class as cls.
# 26. staticmethod() does not automatically receive self or cls.
# 27. property() creates managed attributes.
# 28. eval() evaluates expressions.
# 29. exec() executes code.
# 30. compile() compiles source code.
# 31. eval() and exec() must not process untrusted input.
# 32. bytes objects are immutable.
# 33. bytearray objects are mutable.
# 34. memoryview provides access to buffer data.
# 35. aiter() and anext() support asynchronous iteration.
