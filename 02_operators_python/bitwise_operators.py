# ============================================================
# PYTHON BITWISE OPERATORS WITH BOOLEAN VALUES
# ============================================================

# IMPORTANT:
# In Python:
# True  = 1
# False = 0
#
# bool is a subclass of int.
# Boolean values behave like integers in arithmetic operations.


# ============================================================
# 1. BITWISE AND (&)
# ============================================================

# Returns True only when both Boolean operands are True.

print(True & True)  # True
print(True & False)  # False
print(False & True)  # False
print(False & False)  # False


# ============================================================
# 2. BITWISE OR (|)
# ============================================================

# Returns True when at least one Boolean operand is True.

print(True | True)  # True
print(True | False)  # True
print(False | True)  # True
print(False | False)  # False


# ============================================================
# 3. BITWISE XOR (^)
# ============================================================

# Returns True when Boolean operands are different.

print(True ^ True)  # False
print(True ^ False)  # True
print(False ^ True)  # True
print(False ^ False)  # False


# ============================================================
# 4. BITWISE NOT (~)
# ============================================================

# Formula:
# ~x = -(x + 1)
#
# True behaves like 1
# False behaves like 0

print(~True)  # -2
print(~False)  # -1

# Explanation:
# ~True  = ~1 = -(1 + 1) = -2
# ~False = ~0 = -(0 + 1) = -1


# ============================================================
# 5. LEFT SHIFT (<<)
# ============================================================

# Formula:
# x << n = x * (2 ** n)
#
# Moves bits to the left.

print(True << 1)  # 2
print(True << 2)  # 4
print(True << 3)  # 8

print(False << 2)  # 0

# Explanation:
# True << 2
# = 1 << 2
# = 1 * (2 ** 2)
# = 4

# Binary representation:
# 0001 = 1
# 0100 = 4


# ============================================================
# 6. RIGHT SHIFT (>>)
# ============================================================

# Formula:
# x >> n = x // (2 ** n)
#
# Moves bits to the right.

print(True >> 1)  # 0
print(True >> 2)  # 0
print(True >> 3)  # 0

print(False >> 2)  # 0

# Explanation:
# True >> 2
# = 1 >> 2
# = 1 // 4
# = 0


# ============================================================
# 7. BITWISE OPERATORS VS LOGICAL OPERATORS
# ============================================================

# Bitwise AND vs Logical AND

print(True & False)  # False
print(True and False)  # False

# Bitwise OR vs Logical OR

print(True | False)  # True
print(True or False)  # True

# Bitwise NOT vs Logical NOT

print(~True)  # -2
print(not True)  # False

print(~False)  # -1
print(not False)  # True


# ============================================================
# 8. LOGICAL AND / OR WITH INTEGER VALUES
# ============================================================

# Logical AND returns the first falsy operand,
# or the last operand if all are truthy.

print(10 and 20)  # 20
print(0 and 20)  # 0
print(10 and 0)  # 0

# Logical OR returns the first truthy operand,
# or the last operand if all are falsy.

print(10 or 20)  # 10
print(0 or 20)  # 20
print(10 or 0)  # 10


# ============================================================
# 9. CHECK RETURN TYPES
# ============================================================

print(type(True & False))  # <class 'bool'>
print(type(True | False))  # <class 'bool'>
print(type(True ^ False))  # <class 'bool'>

print(type(~True))  # <class 'int'>
print(type(True << 2))  # <class 'int'>
print(type(True >> 2))  # <class 'int'>


# ============================================================
# 10. IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. bool is a subclass of int.
# 2. True behaves like 1 and False behaves like 0.
# 3. &, | and ^ on two bool values return bool.
# 4. ~True returns -2, not False.
# 5. Use "not" for logical negation.
# 6. Left shift multiplies integers by powers of 2.
# 7. Right shift performs floor division by powers of 2.
# 8. "and" and "or" use short-circuit evaluation.
# 9. Bitwise & and | do not short-circuit.
# 10. Logical "and" and "or" can return operands directly.
