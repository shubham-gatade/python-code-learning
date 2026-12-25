# Python **n: Variable-Length Keyword Arguments

# In Python, **n allows a function to accept any number of keyword arguments.

# These arguments are collected into a dictionary (dict).

# *n → Collects positional arguments into a tuple.
# **n → Collects keyword arguments into a dictionary.
# 1. Complete Code for VS Code (With Commented Outputs)

# ============================================================
# Topic: Variable-Length Keyword Arguments (**kwargs)
# Concept: **n collects keyword arguments into a dictionary
# ============================================================


def display(**n):
    print(n)
    print(type(n))


display()
# Output:
# {}
# <class 'dict'>

display(name="Shubham")
# Output:
# {'name': 'Shubham'}
# <class 'dict'>

display(name="Shubham", age=30)
# Output:
# {'name': 'Shubham', 'age': 30}
# <class 'dict'>

display(name="Shubham", age=30, city="Pune")
# Output:
# {'name': 'Shubham', 'age': 30, 'city': 'Pune'}
# <class 'dict'>


# ============================================================
# IMPORTANT NOTES
# ============================================================

# 1. **n accepts zero or more keyword arguments.
# 2. All keyword arguments are stored in a dictionary.
# 3. Dictionary keys are argument names.
# 4. Dictionary values are the supplied argument values.
# 5. The name 'n' can be anything.
# 6. **kwargs is the standard naming convention.
# ============================================================


def display(*args, **kwargs):
    print("Positional Arguments:", args)
    print("Keyword Arguments:", kwargs)


display(10, 20, 30, name="Shubham", age=30)

# Output:
# Positional Arguments: (10, 20, 30)
# Keyword Arguments: {'name': 'Shubham', 'age': 30}
