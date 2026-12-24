class Test:
    a = 777

    @classmethod
    def m1(cls):
        cls.a = 888

    @staticmethod
    def m2():
        Test.a = 999


print(Test.a)  # 777

Test.m1()  # Changes Test.a to 888

print(Test.a)  # 888

Test.m2()  # Changes Test.a to 999

print(Test.a)  # 999
