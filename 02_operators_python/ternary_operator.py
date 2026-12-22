# ============================================================
# PYTHON CONDITIONAL / TERNARY OPERATOR
# ============================================================

# Syntax:
# value_if_true if condition else value_if_false


# ============================================================
# EXAMPLE 1: FIND MAXIMUM OF THREE NUMBERS
# ============================================================

a, b = 10, 20
x = 30 if a < b else 40
print(x)

# Output:
# 30


# ============================================================
# EXAMPLE 2: COMPARE TWO NUMBERS
# ============================================================

a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))

print(
    "Both numbers are equal"
    if a == b
    else "First Number is Greater" if a > b else "Second Number is Greater"
)

# Example Input:
# Enter First Number: 10
# Enter Second Number: 20
#
# Output:
# Second Number is Greater


# ============================================================
# EXAMPLE 3: FIND MINIMUM OF THREE NUMBERS
# ============================================================

a, b, c = 10, 20, 30

minimum = a if a < b and a < c else b if b < c else c

print("Minimum Value:", minimum)

# Output:
# Minimum Value: 10


# ============================================================
# EXAMPLE 4: CHECK EVEN OR ODD
# ============================================================

num = 10

result = "Even" if num % 2 == 0 else "Odd"

print(result)

# Output:
# Even


# ============================================================
# EXAMPLE 5: CHECK POSITIVE, NEGATIVE OR ZERO
# ============================================================

num = -10

result = "Positive" if num > 0 else "Negative" if num < 0 else "Zero"

print(result)

# Output:
# Negative

maximum = a if a > b and a > c else b if b > c else c

# Python evaluates it as:
maximum = a if (a > b and a > c) else (b if b > c else c)


# ============================================================
# IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. Python does not use the C/Java ternary syntax:
#    condition ? value1 : value2

# 2. Python uses:
#    value1 if condition else value2

# 3. Conditional expressions return a value.

# 4. Nested conditional expressions are supported.

# 5. Only the selected expression is evaluated.

# 6. For complex conditions, if-elif-else is usually more readable.
