# ============================================================
# PYTHON ASSIGNMENT OPERATORS
# ============================================================

# ============================================================
# 1. SIMPLE ASSIGNMENT (=)
# ============================================================

# Assigns a value to a variable.

a = 10
print(a)  # 10


# ============================================================
# 2. ADDITION ASSIGNMENT (+=)
# ============================================================

# a += 5 is equivalent to a = a + 5

a = 10
a += 5
print(a)  # 15


# ============================================================
# 3. SUBTRACTION ASSIGNMENT (-=)
# ============================================================

# a -= 5 is equivalent to a = a - 5

a = 10
a -= 5
print(a)  # 5


# ============================================================
# 4. MULTIPLICATION ASSIGNMENT (*=)
# ============================================================

# a *= 5 is equivalent to a = a * 5

a = 10
a *= 5
print(a)  # 50


# ============================================================
# 5. DIVISION ASSIGNMENT (/=)
# ============================================================

# a /= 5 is equivalent to a = a / 5
# Normal division returns float.

a = 10
a /= 5
print(a)  # 2.0


# ============================================================
# 6. FLOOR DIVISION ASSIGNMENT (//=)
# ============================================================

# a //= 3 is equivalent to a = a // 3
# Floor division rounds down to the nearest integer.

a = 10
a //= 3
print(a)  # 3


# ============================================================
# 7. MODULUS ASSIGNMENT (%=)
# ============================================================

# a %= 3 is equivalent to a = a % 3
# Returns the remainder.

a = 10
a %= 3
print(a)  # 1


# ============================================================
# 8. EXPONENTIATION ASSIGNMENT (**=)
# ============================================================

# a **= 3 is equivalent to a = a ** 3

a = 2
a **= 3
print(a)  # 8


# ============================================================
# 9. BITWISE AND ASSIGNMENT (&=)
# ============================================================

# a &= 3 is equivalent to a = a & 3

a = 5  # Binary: 0101
a &= 3  # Binary: 0011
print(a)  # 1


# ============================================================
# 10. BITWISE OR ASSIGNMENT (|=)
# ============================================================

# a |= 3 is equivalent to a = a | 3

a = 5  # Binary: 0101
a |= 3  # Binary: 0011
print(a)  # 7


# ============================================================
# 11. BITWISE XOR ASSIGNMENT (^=)
# ============================================================

# a ^= 3 is equivalent to a = a ^ 3

a = 5  # Binary: 0101
a ^= 3  # Binary: 0011
print(a)  # 6


# ============================================================
# 12. LEFT SHIFT ASSIGNMENT (<<=)
# ============================================================

# a <<= 2 is equivalent to a = a << 2

a = 5
a <<= 2
print(a)  # 20


# ============================================================
# 13. RIGHT SHIFT ASSIGNMENT (>>=)
# ============================================================

# a >>= 2 is equivalent to a = a >> 2

a = 20
a >>= 2
print(a)  # 5


# ============================================================
# 14. MULTIPLE ASSIGNMENT
# ============================================================

# Assign multiple variables in one statement.

a, b, c = 10, 20, 30

print(a)  # 10
print(b)  # 20
print(c)  # 30


# ============================================================
# 15. CHAINED ASSIGNMENT
# ============================================================

# Assign the same value to multiple variables.

a = b = c = 100

print(a)  # 100
print(b)  # 100
print(c)  # 100


# ============================================================
# 16. SWAPPING VARIABLES
# ============================================================

# Swap values without using a temporary variable.

a = 10
b = 20

a, b = b, a

print(a)  # 20
print(b)  # 10


# ============================================================
# 17. WALRUS OPERATOR (:=)
# ============================================================

# Assignment expression operator.
# Assigns a value as part of an expression.

if (n := len("Python")) > 5:
    print(n)  # 6


# ============================================================
# IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. = is the simple assignment operator.
# 2. +=, -=, *=, /= etc. are augmented assignment operators.
# 3. /= performs normal division and returns a float for integers.
# 4. //= performs floor division.
# 5. %= returns the remainder.
# 6. **= performs exponentiation.
# 7. &=, |= and ^= perform bitwise operations.
# 8. <<= and >>= perform bit shifting.
# 9. Multiple assignment supports unpacking.
# 10. Chained assignment assigns the same object to variables.
# 11. Python supports swapping using a, b = b, a.
# 12. := is an assignment expression, not augmented assignment.
