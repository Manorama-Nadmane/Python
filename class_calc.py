class Calculator:
    def __init__(self,No1,No2):
        self.No1 = No1
        self.No2 = No2
        self.Addition()
        self.Substraction()
        self.Multiplication()
        self.Division()
        self.Power()
        self.Square()
       
    def Addition(self):
        print()
        print("-----Addition-----")
        print("First Number is :",self.No1)
        print("Second Number is :",self.No2)
        print("Addition of Both Numbers is : ",self.No1+self.No2)

    def Substraction(self):
        print()
        print("-----Substraction-----")
        print("First Number is :",self.No1)
        print("Second Number is :",self.No2)
        print("Substraction of First Number Minus Second Number is : ",self.No1-self.No2)
        print("Substraction of Second Number Minus First Number is : ",self.No2-self.No1)

    def Multiplication(self):
        print()
        print("-----Multiplication-----")
        print("First Number is :",self.No1)
        print("Second Number is :",self.No2)
        print("Multiplication of Both Numbers is : ",self.No1*self.No2)

    def Division(self):
        print()
        print("-----Division-----")
        print("First Number is :",self.No1)
        print("Second Number is :",self.No2)
        print("Division of First Number Divided by Second Number is : ",self.No1/self.No2)
        print("Division of Second Number Divided by First Number is : ",self.No2/self.No1)

    def Power(self):
        print()
        print("-----Power-----")
        print("First Number is :",self.No1)
        print("Second Number is :",self.No2)
        print("Power of First Number to Second Number is : ",self.No1**self.No2)
        print("Power of Second Number to First Number is : ",self.No2**self.No1)
        

    def Square(self):
        print()
        print("-----Square-----")
        print("First Number is :",self.No1)
        print("Second Number is :",self.No2)
        print("Square of First Number is : ",self.No1*self.No1)
        print("Square of Second Number is : ",self.No2*self.No2)


No1 = int(input("Enter a Number : "))
No2 = int(input("Enter a Number : "))

obj =Calculator(No1,No2)
