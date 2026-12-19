class Test:
    a = 10

t1 = Test()
del t1.a
del Test.a
print(t1.a)