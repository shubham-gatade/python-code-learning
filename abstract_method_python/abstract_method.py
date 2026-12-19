import abc
class Test(abc.ABC):
    @abc.abstractmethod
    def m1():
        pass



class Impl(Test):
    def m1(self):
        print('rade rapate')

a=Impl()
a.m1()
