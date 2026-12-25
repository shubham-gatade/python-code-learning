name = "durga"
salary = 10000
age = 48
print("{}'s salary is {} and his age is {}".format(name, salary, age))
print("{0}'s salary is {1} and his age is {2}".format(name, salary, age))
print("{x}'s salary is {y} and his age is {z}".format(z=age, y=salary, x=name))

print("The integer number is: {}".format(123))
print("The integer number is: {:d}".format(123))
print("The integer number is: {:5d}".format(123))
print("The integer number is: {:05d}".format(123))

print("The float number is: {}".format(123.4567))
print("The float number is: {:f}".format(123.4567))
print("The float number is: {:8.3f}".format(123.4567))
print("The float number is: {:08.3f}".format(123.4567))
print("The float number is: {:08.3f}".format(123.45))
print("The float number is: {:08.3f}".format(786786123.45))

# ============================================================
# Topic: String Formatting - Alignment Operators
# ============================================================

# 1. Default alignment (right alignment for integers)
print("{:5d}".format(12))
# Output: '   12'
# Explanation: Width = 5, number = 2 digits, 3 spaces before 12


# 2. Left alignment
print("{:<5d}".format(12))
# Output: '12   '
# Explanation: 12 is left-aligned, followed by 3 spaces


# 3. Left alignment with zero-padding
print("{:<05d}".format(12))
# Output: '12000'
# Explanation: 12 is left-aligned, followed by 3 zeros


# 4. Right alignment
print("{:>5d}".format(12))
# Output: '   12'
# Explanation: 3 spaces before 12


# 5. Right alignment with zero-padding
print("{:>05d}".format(12))
# Output: '00012'
# Explanation: 3 zeros before 12


# 6. Center alignment
print("{:^5d}".format(12))
# Output: ' 12  '
# Explanation: 12 is centered with spaces on both sides


# 7. Sign-aware alignment
print("{:=5d}".format(-12))
# Output: '-  12'
# Explanation: Minus sign remains at the beginning.
# Two spaces are inserted between the sign and digits.


# 8. Center alignment with float precision
print("{:^10.3f}".format(12.23456))
# Output: '  12.235  '
# Explanation:
# 12.23456 rounds to 12.235
# Width = 10
# Number length = 6
# Remaining 4 spaces are divided equally


# 9. Sign-aware alignment with float precision
print("{:=8.3f}".format(-12.23456))
# Output: '- 12.235'
# Explanation:
# -12.23456 rounds to -12.235
# Width = 8
# Formatted number length = 7
# One space is inserted after the minus sign


# ============================================================
# Important Notes
# ============================================================

# <  : Left alignment
# >  : Right alignment
# ^  : Center alignment
# =  : Padding between sign and number
#
# d  : Decimal integer
# f  : Fixed-point floating number
#
# 5  : Minimum field width of 5 characters
# 05 : Minimum width 5 with zero-padding
#
# .3f : Exactly 3 digits after the decimal point
#
# Width includes digits, decimal point, sign, and padding.
# ============================================================