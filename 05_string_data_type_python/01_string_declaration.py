# ==========================================
# PYTHON STRING DECLARATION
# ==========================================

# 1. Single Quotes
s1 = "Hello Python"
print("Single Quotes:", s1)

# 2. Double Quotes
s2 = "Hello Python"
print("Double Quotes:", s2)

# 3. Triple Single Quotes
s3 = """Hello Python"""
print("Triple Single Quotes:", s3)

# 4. Triple Double Quotes
s4 = """Hello Python"""
print("Triple Double Quotes:", s4)

# 5. Empty String
s5 = ""
print("Empty String:", s5)
print("Length:", len(s5))

# 6. Multiline String
s6 = """Python is easy.
Python is powerful.
Python is useful for AI and ML."""

print("Multiline String:")
print(s6)

# 7. Raw String
s7 = r"C:\new\test"
print("Raw String:", s7)

# 8. Formatted String
name = "Shubham"
age = 30

s8 = f"My name is {name} and age is {age}"
print("Formatted String:", s8)

# 9. String using str()
s9 = str(100)
print("String Conversion:", s9)
print("Type:", type(s9))
