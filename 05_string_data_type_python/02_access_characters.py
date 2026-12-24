# ==========================================
# 1. POSITIVE INDEXING
# ==========================================

s = "PYTHON"

print(s[0])  # P
print(s[1])  # Y
print(s[2])  # T
print(s[3])  # H
print(s[4])  # O
print(s[5])  # N

print(s[6])  # IndexError: string index out of range

multiline_string = """Shubham
Dattatray
Gatade"""
print(multiline_string[8])

# ==========================================
# 2. NEGATIVE INDEXING
# ==========================================

s = "PYTHON"

print(s[-1])  # N
print(s[-2])  # O
print(s[-3])  # H
print(s[-4])  # T
print(s[-5])  # Y
print(s[-6])  # P

# print(s[-7])  # IndexError: string index out of range

# ==========================================
# 3. FIRST AND LAST CHARACTER
# ==========================================

s = "Python Programming"

print(s[0])  # P
print(s[-1])  # g

print(s[len(s) - 1])  # g

print(len(s))  # 18

# ==========================================
# 4. ACCESS USING FOR LOOP
# ==========================================

s = "PYTHON"

for ch in s:
    print(ch)

# Output:
# P
# Y
# T
# H
# O
# N

# ==========================================
# 5. ACCESS USING RANGE()
# ==========================================

s = "PYTHON"

for i in range(len(s)):
    print(i, s[i])

# Output:
# 0 P
# 1 Y
# 2 T
# 3 H
# 4 O
# 5 N

# ==========================================
# 5. ACCESS USING RANGE()
# ==========================================

s = "PYTHON"

for i in range(len(s)):
    print(i, s[i])

# Output:
# 0 P
# 1 Y
# 2 T
# 3 H
# 4 O
# 5 N

# ==========================================
# 7. STRING SLICING
# ==========================================

s = "PYTHON PROGRAMMING"

print(s[0:6])  # PYTHON
print(s[7:18])  # PROGRAMMING
print(s[:6])  # PYTHON
print(s[7:])  # PROGRAMMING
print(s[:])  # PYTHON PROGRAMMING

print(s[::2])  # PTO RGA MN
print(s[1::2])  # YHNPORMIG
print(s[::-1])  # GNIMMARGORP NOHTYP

print(s[-11:])  # PROGRAMMING
print(s[-1])  # G

# ==========================================
# 8. REVERSE CHARACTER ACCESS
# ==========================================

s = "PYTHON"

for i in range(len(s) - 1, -1, -1):
    print(s[i])

# Output:
# N
# O
# H
# T
# Y
# P

s = "PYTHON"

for i in range(-1, -len(s) - 1, -1):
    print(s[i])

# Output:
# N
# O
# H
# T
# Y
# P

# ==========================================
# 9. ENUMERATE()
# ==========================================

s = "PYTHON"

for index, char in enumerate(s):
    print(index, char)

# Output:
# 0 P
# 1 Y
# 2 T
# 3 H
# 4 O
# 5 N

# ==========================================
# 10. USER INPUT
# ==========================================

s = input("Enter a string: ")

if len(s) > 0:
    print("First Character:", s[0])
    print("Last Character:", s[-1])
else:
    print("String is empty")

# Example Input:
# Python

# Output:
# First Character: P
# Last Character: n


# ==========================================
# 11. HANDLE INDEX ERROR
# ==========================================

s = "PYTHON"

try:
    print(s[10])
except IndexError:
    print("Invalid index")

# Output:
# Invalid index

# ==========================================
# 12. STRING IMMUTABILITY
# ==========================================

s = "PYTHON"

print(s[0])  # P
# s[0] = "J"       # TypeError
s = "J" + s[1:]
print(s)  # JYTHON
