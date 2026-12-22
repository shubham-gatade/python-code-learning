a = 10
b = 5

print(f"{a} == {b}:", a == b)  # False
print(f"{a} != {b}:", a != b)  # True
print(f"{a} > {b}:", a > b)  # True
print(f"{a} < {b}:", a < b)  # False
print(f"{a} >= {b}:", a >= b)  # True
print(f"{a} <= {b}:", a <= b, sep="")  # False

a = "durga"
b = "durga"
print()
print("a > b :", a > b)  # False
print("a >= b :", a >= b)  # True
print("a < b :", a < b)  # False
print("a <= b :", a <= b)  # True
print("a == b :", a == b)  # True
print("a != b :", a != b)  # False

print()
print(10 < 20)  # True
print(10 < 20 < 30)  # True
print(10 < 20 < 30 < 40)  # True
print(10 < 20 < 30 < 40 > 50)  # False
