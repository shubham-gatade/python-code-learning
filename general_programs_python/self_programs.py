class Dog:
    def __init__(self, name):
        self.name = name  # Attaches 'name' to this specific Dog instance

    def bark(self):
        return f"{self.name} says woof!"


dog1 = Dog("Buddy")
dog2 = Dog("Max")

print(dog1.bark())  # Output: Buddy says woof!
print(dog2.bark())  # Output: Max says woof!
