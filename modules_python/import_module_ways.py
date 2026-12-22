# Method 1: Recommended
import math

print(math.sqrt(25))  # 5.0

# Method 2: Import specific functions
from math import sqrt, factorial, pi

print(sqrt(36))  # 6.0
print(factorial(5))  # 120
print(pi)  # 3.141592653589793

# Method 3: Import with alias
import math as m

print(m.ceil(4.2))  # 5
