# Python: Mutable Default Argument Pitfall

# In Python, default argument values are evaluated once when the function is defined,
# not every time the function is called.

# This can cause unexpected behavior when using mutable objects such as:

# list ([])
# dict ({})
# set (set())

# 1. Problem: Mutable Default List

# ============================================================
# Topic: Mutable Default Argument Pitfall
# ============================================================


def add_item(item, items=[]):
    items.append(item)
    return items


print(add_item(10))
# Output: [10]

print(add_item(20))
# Output: [10, 20]

print(add_item(30))
# Output: [10, 20, 30]

# Why does this happen?

# You might expect:
# [10]
# [20]
# [30]

# But Python produces:
# [10]
# [10, 20]
# [10, 20, 30]

# Reason: Python creates the default list only once.
# Every call that omits items reuses that same list.

# Step-by-step explanation

# First call:

# add_item(10)
# Default list starts as [].
# Append 10.
# List becomes [10].

# Second call:

# add_item(20)
# Python reuses the existing list [10].
# Append 20.
# List becomes [10, 20].

# Third call:

# add_item(30)
# Python reuses [10, 20].
# Append 30.
# List becomes [10, 20, 30].

# 2. Correct Solution: Use None

# ============================================================
# Correct Way: Using None as Default Argument
# ============================================================


def add_item(item, items=None):

    if items is None:
        items = []

    items.append(item)

    return items


print(add_item(10))
# Output: [10]

print(add_item(20))
# Output: [20]

print(add_item(30))
# Output: [30]

# 3. What Happens When We Pass a List Explicitly?


def add_item(item, items=None):

    if items is None:
        items = []

    items.append(item)
    return items


numbers = [100, 200]

print(add_item(300, numbers))
# Output: [100, 200, 300]

print(numbers)
# Output: [100, 200, 300]

# Important: The function modifies the original list because
# both variables reference the same object.

# If you want to avoid modifying the original list:


def add_item(item, items=None):

    if items is None:
        items = []
    else:
        items = items.copy()

    items.append(item)
    return items


numbers = [100, 200]

print(add_item(300, numbers))
# Output: [100, 200, 300]

print(numbers)
# Output: [100, 200]

# 4. Mutable Default Dictionary Problem


def add_employee(name, salary, employees={}):
    employees[name] = salary
    return employees


print(add_employee("Ram", 50000))
# Output: {'Ram': 50000}

print(add_employee("Shyam", 60000))
# Output: {'Ram': 50000, 'Shyam': 60000}

print(add_employee("John", 70000))
# Output: {'Ram': 50000, 'Shyam': 60000, 'John': 70000}


# Correct Version
def add_employee(name, salary, employees=None):

    if employees is None:
        employees = {}

    employees[name] = salary

    return employees


print(add_employee("Ram", 50000))
# Output: {'Ram': 50000}

print(add_employee("Shyam", 60000))
# Output: {'Shyam': 60000}

print(add_employee("John", 70000))
# Output: {'John': 70000}


# 5. Prove That Python Reuses the Same Object
def test(items=[]):
    print(id(items))


test()
test()
test()

# Output:
# Same object ID in all three calls


# Now compare:


def test(items=None):
    if items is None:
        items = []

    print(id(items))


test()
test()
test()

# Each call creates a new list.
# IDs may still repeat because Python can reuse
# memory addresses after objects are destroyed.

# 7. Important Interview Questions

# Q1. When are Python default arguments evaluated?
# When the function definition executes.

# Q2. Why is items=[] potentially dangerous?
# Because the same list is reused across function calls that omit the argument.

# Q3. Are immutable defaults safe?
# Generally, yes.

# def greet(name="Guest"):
#     print(name)

# Strings, integers, and tuples containing immutable values do not have the same mutation problem.

# Q4. Can mutable defaults ever be useful?
# Yes. They can intentionally preserve state between function calls, but this behavior should be explicit and carefully controlled.

# Q5. Why use is None instead of == None?
# None is a singleton, so identity comparison using is None is the recommended approach.

# Final Rule to Remember
# ❌ Avoid:

# def process(data=[]):
#     pass

# ✅ Prefer:

# def process(data=None):
#     if data is None:
#         data = []

# Key takeaway: Mutable default arguments can unexpectedly share state between function calls.
# Use None as the default and create a fresh mutable object inside the function when independent
# state is required.
