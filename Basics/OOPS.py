
class Calculator:

    aa = 100

    def __init__(self,a,b):
        self.firstNum = a
        self.secondNum = b
        print("python")

    def getData(self):
        print("I am executing this method")

    def summ(self):
        return self.firstNum + self.secondNum + self.aa

obj = Calculator(2,3)

obj.getData()
print(obj.summ())
print(obj.aa)



