class Test:
    a = 10

    def __init__(self):
        print(self.a)  # 10
        print(Test.a)  # 10

    def m1(self):
        print(self.a)  # 10
        print(Test.a)  # 10

    @classmethod
    def m2(cls):
        print(cls.a)  # 10
        print(Test.a)  # 10

    @staticmethod
    def m3():
        print(Test.a)  # 10


t = Test()  # 10, 10 (constructor)
print(Test.a)  # 10
print(t.a)  # 10
t.m1()  # 10, 10
t.m2()  # 10, 10
t.m3()  # 10
