# ============================================================
# PYTHON IDENTITY OPERATORS
# ============================================================

# Identity operators:
# 1. is
# 2. is not
#
# is     -> Checks whether two references point to the same object.
# is not -> Checks whether two references point to different objects.
#
# IMPORTANT:
# == compares values.
# is compares object identity.


# ============================================================
# EXAMPLE 1: SAME OBJECT
# ============================================================

a = [10, 20, 30]
b = a

print(a is b)  # True
print(a is not b)  # False

print(id(a))
print(id(b))

# Both variables reference the same list object.
# Therefore, their IDs are identical.


# ============================================================
# EXAMPLE 2: DIFFERENT OBJECTS WITH SAME VALUES
# ============================================================

a = [10, 20, 30]
b = [10, 20, 30]

print(a == b)  # True
print(a is b)  # False
print(a is not b)  # True

print(id(a))
print(id(b))

# == returns True because list contents are equal.
# is returns False because these are different list objects.


# ============================================================
# EXAMPLE 3: IDENTITY VS EQUALITY
# ============================================================

a = [10, 20]
b = a
c = [10, 20]

print(a == b)  # True
print(a is b)  # True

print(a == c)  # True
print(a is c)  # False

# a and b reference the same object.
# a and c reference different objects with equal values.


# ============================================================
# EXAMPLE 4: INTEGER OBJECTS
# ============================================================

a = 100
b = 100

print(a == b)  # True

# Do not use 'is' to compare integer values.
# Python may reuse certain integer objects as an optimization.
# Identity behavior should not be relied upon for value comparison.

print(a is b)  # Implementation-dependent behavior


# ============================================================
# EXAMPLE 5: STRINGS
# ============================================================

a = "Python"
b = "Python"

print(a == b)  # True

# Python may reuse string objects through interning.
# Therefore, use == to compare string values.

print(a is b)  # Do not rely on this result.


# ============================================================
# EXAMPLE 6: NONE COMPARISON
# ============================================================

a = None

print(a is None)  # True
print(a is not None)  # False

# Recommended way to compare with None:
# Use 'is None' instead of '== None'.


# ============================================================
# EXAMPLE 7: OBJECT REFERENCES
# ============================================================


class Employee:
    pass


e1 = Employee()
e2 = Employee()
e3 = e1

print(e1 is e2)  # False
print(e1 is e3)  # True

print(id(e1))
print(id(e2))
print(id(e3))

# e1 and e2 are different objects.
# e1 and e3 reference the same object.


# ============================================================
# EXAMPLE 8: MUTABLE OBJECTS
# ============================================================

a = [10, 20]
b = a

b.append(30)

print(a)  # [10, 20, 30]
print(b)  # [10, 20, 30]

print(a is b)  # True

# Both variables reference the same mutable list.
# Modifying the list through b also affects what a sees.


# ============================================================
# EXAMPLE 9: SHALLOW COPY
# ============================================================

a = [10, 20, 30]
b = a.copy()

print(a == b)  # True
print(a is b)  # False

# copy() creates a new outer list object.
# Values are equal, but object identities are different.


# ============================================================
# EXAMPLE 10: IDENTITY OPERATORS WITH BOOLEAN VALUES
# ============================================================

a = True
b = True
c = False

print(a is b)  # True
print(a is c)  # False
print(a is not c)  # True

# True and False are singleton Boolean objects.


# ============================================================
# IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. Python supports two identity operators:
#    is and is not.

# 2. 'is' checks object identity.

# 3. 'is not' checks whether objects are different.

# 4. '==' checks value equality.

# 5. Two different objects can contain equal values.

# 6. Multiple variables can reference the same object.

# 7. id() returns an object's identity as an integer.

# 8. Use 'is None' to check for None.

# 9. Do not use 'is' for integer or string value comparison.

# 10. Object identity and value equality are different concepts.
