
from OOPS import Calculator

class ChildImpl(Calculator):

    num2 = 100

    def __init__(self):
        Calculator.__init__(self, 4,5)

    def getData1(self):
        return self.num2 + self.aa + self.summ()


obj1 = ChildImpl()
print(obj1.getData1())

