import math
import sys

# ============================================================
# 1. MATH MODULE INFORMATION
# ============================================================

print("\n========== MATH MODULE INFORMATION ==========")

print("Python Version:", sys.version)
print("Available math functions:")
print(dir(math))


# ============================================================
# 2. MATHEMATICAL CONSTANTS
# ============================================================

print("\n========== CONSTANTS ==========")

print(math.pi)  # 3.141592653589793
print(math.e)  # 2.718281828459045
print(math.tau)  # 6.283185307179586
print(math.inf)  # inf
print(math.nan)  # nan

# pi  = Circle constant
# e   = Euler's number
# tau = 2 * pi
# inf = Positive infinity
# nan = Not a Number


# ============================================================
# 3. CEIL FUNCTION
# ============================================================

# ceil(x) returns the smallest integer >= x.

print("\n========== CEIL ==========")

print(math.ceil(10.1))  # 11
print(math.ceil(10.9))  # 11
print(math.ceil(-10.1))  # -10
print(math.ceil(-10.9))  # -10
print(math.ceil(10.0))  # 10


# ============================================================
# 4. FLOOR FUNCTION
# ============================================================

# floor(x) returns the largest integer <= x.

print("\n========== FLOOR ==========")

print(math.floor(10.1))  # 10
print(math.floor(10.9))  # 10
print(math.floor(-10.1))  # -11
print(math.floor(-10.9))  # -11


# ============================================================
# 5. TRUNC FUNCTION
# ============================================================

# trunc(x) removes the fractional part.
# It truncates toward zero.

print("\n========== TRUNC ==========")

print(math.trunc(10.9))  # 10
print(math.trunc(-10.9))  # -10
print(math.trunc(5.99))  # 5


# ============================================================
# 6. CEIL VS FLOOR VS TRUNC VS ROUND
# ============================================================

print("\n========== ROUNDING COMPARISON ==========")

x = -5.7

print(math.ceil(x))  # -5
print(math.floor(x))  # -6
print(math.trunc(x))  # -5
print(round(x))  # -6

# round() is a built-in Python function.
# It is not part of the math module.

# Python round() uses ties-to-even rounding.

print(round(2.5))  # 2
print(round(3.5))  # 4


# ============================================================
# 7. ABSOLUTE VALUE
# ============================================================

print("\n========== ABSOLUTE VALUE ==========")

print(math.fabs(-10))  # 10.0
print(math.fabs(10.5))  # 10.5

print(abs(-10))  # 10
print(abs(-10.5))  # 10.5

# abs() is a built-in function.
# math.fabs() returns a float for ordinary real numbers.


# ============================================================
# 8. POWER FUNCTION
# ============================================================

print("\n========== POWER ==========")

print(math.pow(2, 3))  # 8.0
print(math.pow(5, 2))  # 25.0
print(math.pow(9, 0.5))  # 3.0

print(2**3)  # 8
print(pow(2, 3))  # 8

# math.pow() converts arguments to floats.
# ** supports exact integer exponentiation.


# ============================================================
# 9. SQUARE ROOT
# ============================================================

print("\n========== SQUARE ROOT ==========")

print(math.sqrt(25))  # 5.0
print(math.sqrt(100))  # 10.0
print(math.sqrt(2))  # 1.4142135623730951

# math.sqrt(-25) raises ValueError.
# Use cmath for complex-number square roots.


# ============================================================
# 10. CUBE ROOT
# ============================================================

print("\n========== CUBE ROOT ==========")

print(math.cbrt(27))  # Approximately 3.0
print(math.cbrt(-8))  # -2.0

# math.cbrt() is available from Python 3.11.


# ============================================================
# 11. INTEGER SQUARE ROOT
# ============================================================

print("\n========== INTEGER SQUARE ROOT ==========")

print(math.isqrt(25))  # 5
print(math.isqrt(26))  # 5
print(math.isqrt(99))  # 9

# Returns floor(sqrt(n)) exactly for nonnegative integers.


# ============================================================
# 12. FACTORIAL
# ============================================================

print("\n========== FACTORIAL ==========")

print(math.factorial(0))  # 1
print(math.factorial(1))  # 1
print(math.factorial(5))  # 120
print(math.factorial(6))  # 720

# 5! = 5 * 4 * 3 * 2 * 1 = 120


# ============================================================
# 13. GREATEST COMMON DIVISOR
# ============================================================

print("\n========== GCD ==========")

print(math.gcd(12, 18))  # 6
print(math.gcd(24, 36))  # 12
print(math.gcd(12, 18, 30))  # 6

# GCD = Largest positive integer dividing all inputs.


# ============================================================
# 14. LEAST COMMON MULTIPLE
# ============================================================

print("\n========== LCM ==========")

print(math.lcm(4, 6))  # 12
print(math.lcm(12, 18))  # 36
print(math.lcm(4, 6, 8))  # 24


# ============================================================
# 15. COMBINATIONS
# ============================================================

print("\n========== COMBINATIONS ==========")

print(math.comb(5, 2))  # 10
print(math.comb(10, 3))  # 120

# Order does NOT matter.
#
# Formula:
# nCr = n! / (r! * (n-r)!)


# ============================================================
# 16. PERMUTATIONS
# ============================================================

print("\n========== PERMUTATIONS ==========")

print(math.perm(5, 2))  # 20
print(math.perm(5, 3))  # 60

# Order matters.
#
# Formula:
# nPr = n! / (n-r)!


# ============================================================
# 17. EXPONENTIAL FUNCTIONS
# ============================================================

print("\n========== EXPONENTIAL ==========")

print(math.exp(0))  # 1.0
print(math.exp(1))  # 2.718281828459045
print(math.exp2(3))  # 8.0

print(math.expm1(0.001))

# exp(x)   = e ** x
# exp2(x)  = 2 ** x
# expm1(x) = e ** x - 1
#
# expm1() improves precision for small x.


# ============================================================
# 18. LOGARITHMIC FUNCTIONS
# ============================================================

print("\n========== LOGARITHMS ==========")

print(math.log(math.e))  # 1.0
print(math.log(100, 10))  # 2.0
print(math.log10(1000))  # 3.0
print(math.log2(8))  # 3.0
print(math.log1p(0.001))

# log(x)       = Natural logarithm
# log(x, base) = Logarithm using a specified base
# log10(x)     = Base-10 logarithm
# log2(x)      = Base-2 logarithm
# log1p(x)     = log(1+x), accurate for small x


# ============================================================
# 19. ANGLE CONVERSION
# ============================================================

print("\n========== ANGLE CONVERSION ==========")

print(math.radians(180))  # pi
print(math.radians(90))  # pi / 2

print(math.degrees(math.pi))  # 180.0
print(math.degrees(math.pi / 2))  # 90.0


# ============================================================
# 20. TRIGONOMETRIC FUNCTIONS
# ============================================================

print("\n========== TRIGONOMETRY ==========")

angle = math.radians(30)

print(math.sin(angle))  # Approximately 0.5
print(math.cos(angle))
print(math.tan(angle))

# Trigonometric functions accept radians.


# ============================================================
# 21. INVERSE TRIGONOMETRIC FUNCTIONS
# ============================================================

print("\n========== INVERSE TRIGONOMETRY ==========")

print(math.degrees(math.asin(0.5)))  # Approximately 30
print(math.degrees(math.acos(0.5)))  # Approximately 60
print(math.degrees(math.atan(1)))  # 45.0

print(math.atan2(1, 1))  # pi / 4


# ============================================================
# 22. HYPERBOLIC FUNCTIONS
# ============================================================

print("\n========== HYPERBOLIC ==========")

print(math.sinh(1))
print(math.cosh(1))
print(math.tanh(1))

print(math.asinh(1))
print(math.acosh(2))
print(math.atanh(0.5))


# ============================================================
# 23. SUMMATION
# ============================================================

print("\n========== SUMMATION ==========")

numbers = [0.1, 0.2, 0.3]

print(sum(numbers))
print(math.fsum(numbers))

# fsum() is designed for accurate floating-point summation.


# ============================================================
# 24. PRODUCT
# ============================================================

print("\n========== PRODUCT ==========")

numbers = [2, 3, 4]

print(math.prod(numbers))  # 24
print(math.prod(numbers, start=2))  # 48


# ============================================================
# 25. DISTANCE BETWEEN POINTS
# ============================================================

print("\n========== DISTANCE ==========")

point1 = (0, 0)
point2 = (3, 4)

print(math.dist(point1, point2))  # 5.0


# ============================================================
# 26. HYPOTENUSE
# ============================================================

print("\n========== HYPOTENUSE ==========")

print(math.hypot(3, 4))  # 5.0
print(math.hypot(3, 4, 12))  # 13.0


# ============================================================
# 27. FLOATING-POINT COMPARISON
# ============================================================

print("\n========== ISCLOSE ==========")

a = 0.1 + 0.2
b = 0.3

print(a == b)  # False
print(math.isclose(a, b))  # True

print(math.isclose(a, b, rel_tol=1e-9, abs_tol=0.0))


# ============================================================
# 28. INFINITY AND NAN
# ============================================================

print("\n========== INFINITY AND NAN ==========")

x = math.inf
y = math.nan

print(math.isinf(x))  # True
print(math.isnan(y))  # True
print(math.isfinite(10))  # True
print(math.isfinite(x))  # False

# NaN is not equal to itself.

print(y == y)  # False


# ============================================================
# 29. FLOATING-POINT REMAINDER
# ============================================================

print("\n========== REMAINDER ==========")

print(math.fmod(10, 3))  # 1.0
print(math.fmod(-10, 3))  # -1.0

print(-10 % 3)  # 2

print(math.remainder(10, 3))  # 1.0
print(math.remainder(7, 2))  # -1.0

# fmod() follows the sign of the dividend.
# % follows the divisor's sign for finite nonzero integers.
# remainder() uses the nearest integer quotient,
# with ties resolved toward the even integer.


# ============================================================
# 30. MODF
# ============================================================

print("\n========== MODF ==========")

print(math.modf(12.75))  # (0.75, 12.0)
print(math.modf(-12.75))  # (-0.75, -12.0)

# Returns:
# (fractional_part, integer_part)
#
# Both components are floats.


# ============================================================
# 31. COPYSIGN
# ============================================================

print("\n========== COPYSIGN ==========")

print(math.copysign(10, -1))  # -10.0
print(math.copysign(-10, 1))  # 10.0


# ============================================================
# 32. FREXP AND LDEXP
# ============================================================

print("\n========== FREXP AND LDEXP ==========")

print(math.frexp(8))  # (0.5, 4)
print(math.ldexp(0.5, 4))  # 8.0

# frexp(x) returns mantissa and exponent.
# x = mantissa * (2 ** exponent)
#
# ldexp() performs the inverse operation.


# ============================================================
# 33. ULP
# ============================================================

print("\n========== ULP ==========")

print(math.ulp(1.0))

# ULP = Unit in the Last Place.
# Useful for understanding floating-point precision.


# ============================================================
# 34. NEXTAFTER
# ============================================================

print("\n========== NEXTAFTER ==========")

print(math.nextafter(1.0, 2.0))

# Returns the next representable floating-point value
# after 1.0 in the direction of 2.0.


# ============================================================
# 35. GAMMA AND LGAMMA
# ============================================================

print("\n========== GAMMA ==========")

print(math.gamma(5))  # 24.0
print(math.lgamma(5))  # log(abs(gamma(5)))

# For positive integers:
# gamma(n) = (n-1)!


# ============================================================
# 36. ERROR FUNCTIONS
# ============================================================

print("\n========== ERROR FUNCTIONS ==========")

print(math.erf(1))
print(math.erfc(1))

# erf() and erfc() are used in probability
# and mathematical statistics.


# ============================================================
# 37. REAL-WORLD EXAMPLE: CIRCLE AREA
# ============================================================

print("\n========== CIRCLE AREA ==========")

radius = 7

area = math.pi * radius**2

print("Circle Area:", area)


# ============================================================
# 38. REAL-WORLD EXAMPLE: COMPOUND INTEREST
# ============================================================

print("\n========== COMPOUND INTEREST ==========")

principal = 10000
rate = 0.08
years = 5

amount = principal * math.pow(1 + rate, years)

print("Final Amount:", round(amount, 2))


# ============================================================
# 39. REAL-WORLD EXAMPLE: PAGINATION
# ============================================================

print("\n========== PAGINATION ==========")

total_records = 103
page_size = 10

total_pages = math.ceil(total_records / page_size)

print("Total Pages:", total_pages)  # 11

# For positive integers, exact alternative:
print((total_records + page_size - 1) // page_size)


# ============================================================
# 40. REAL-WORLD EXAMPLE: EUCLIDEAN DISTANCE
# ============================================================

print("\n========== EUCLIDEAN DISTANCE ==========")

user_location = (10, 20)
store_location = (40, 60)

distance = math.dist(user_location, store_location)

print("Distance:", distance)  # 50.0


# ============================================================
# 41. REAL-WORLD EXAMPLE: VECTOR DOT PRODUCT
# ============================================================

print("\n========== DOT PRODUCT ==========")

vector_a = [1, 2, 3]
vector_b = [4, 5, 6]

# Compatible with older Python versions.
dot_product = math.fsum(a * b for a, b in zip(vector_a, vector_b))

print("Dot Product:", dot_product)  # 32.0

# Python 3.12+ also provides math.sumprod().

if hasattr(math, "sumprod"):
    print(math.sumprod(vector_a, vector_b))


# ============================================================
# 42. OPTIONAL NEWER MATH FUNCTIONS
# ============================================================

print("\n========== OPTIONAL FUNCTIONS ==========")

# math.fma() is available from Python 3.13.
# It performs fused multiply-add with a single rounding.

if hasattr(math, "fma"):
    print("FMA:", math.fma(2.0, 3.0, 4.0))

# Some functions are only available in newer versions.
# Check availability before calling them.

for function_name in ("fmax", "fmin", "signbit", "isnormal", "issubnormal"):
    print(function_name, "available:", hasattr(math, function_name))


# ============================================================
# 43. ERROR HANDLING
# ============================================================

print("\n========== ERROR HANDLING ==========")

try:
    print(math.sqrt(-25))
except ValueError as error:
    print("ValueError:", error)

try:
    print(math.factorial(-5))
except ValueError as error:
    print("ValueError:", error)

try:
    print(math.exp(1000))
except OverflowError as error:
    print("OverflowError:", error)


# ============================================================
# 44. MATH VS CMATH
# ============================================================

print("\n========== MATH VS CMATH ==========")

import cmath

# math.sqrt(-25) raises ValueError.
# cmath supports complex numbers.

print(cmath.sqrt(-25))  # 5j


# ============================================================
# IMPORTANT INTERVIEW POINTS
# ============================================================

# 1. math is a built-in standard library module.
# 2. math.sqrt() returns a float.
# 3. math.isqrt() returns an exact integer square root.
# 4. math.pow() converts operands to float.
# 5. ** can preserve exact integer arithmetic.
# 6. math.ceil() rounds toward positive infinity.
# 7. math.floor() rounds toward negative infinity.
# 8. math.trunc() rounds toward zero.
# 9. round() is a built-in function, not math.round().
# 10. math.factorial(0) returns 1.
# 11. math.gcd() finds the greatest common divisor.
# 12. math.lcm() finds the least common multiple.
# 13. math.comb() ignores order.
# 14. math.perm() considers order.
# 15. math.sin() and math.cos() accept radians.
# 16. math.isclose() helps compare floating-point values.
# 17. math.fsum() improves floating-point summation accuracy.
# 18. math.dist() calculates Euclidean distance.
# 19. math.hypot() calculates Euclidean norm.
# 20. math does not support complex-number operations.
# 21. Use cmath for complex-number mathematics.
# 22. Some functions depend on the Python version.
