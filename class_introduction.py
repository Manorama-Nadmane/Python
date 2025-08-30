#Class is a blueprint of the program which is used to creating objects 
#Class contains various functions which can be accessed using such objects 
#Important Concepts for Object Oriented Programming  
#       Class
#       Objects 
#       Functions 
#       Constructor 
#       Destructor 
#       Object Oriented Properties : 
#                       Data Abstractiion
#                       Polymorphism
#                       Encapsulation
#                       Inheritance



class Student :
    def __init__(self,name , age ,gender,std): #Init Stands for Initialization
        self.name = name 
        self.age  =  age 
        self.gender =  gender 
        self.std = std
    
    def DisplayInfo(self):
        print("-----Student Details-----")
        print("Name     : ",self.name)
        print("Age      : ",self.age)
        print("Gender   : ",self.gender)
        print("Standard : ",self.std)
        
        
obj = Student("Meghsham",24,"M","Post Graduate")
obj1 = Student("PRATIK",24,"M","Post Graduate")

obj.DisplayInfo()
obj1.DisplayInfo()