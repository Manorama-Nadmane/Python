def Addition():
    print("Inside Function")
    No1 = 101
    No2 = 102
    Ans =   No1 +  No2
    return Ans 
    

print("Before Function Call")
Summation = Addition()
print("After Function Call")

print(Summation)

#Default Arguments 
#Default Arguments are given no parameters are received then the 
#values in function declaration will be used 
def my_func(a= 1 , b=3):
    print(a ,  b )
    
my_func()


# Postional Arguments 
# Acceptance of values Depends on Position of Arguments and accepts in given Sequence 

def my_func(a= 1 , b=3):
    print(a ,  b )
    
my_func(4,5)

#Keyword Arguments 
#Based on Keywords used in function Call and Function Declaration 
#if Arguements in Function declaration are used in function calls then those 
#values will be used as per the Keyword irrespective of the postion 

def my_func(a= 1 , b=3):
    print(a ,  b )

my_func(b =20, a= 10 )
my_func()


#Types of Variables


#GLOBAL - Variable that can be used throught code and can not be repeated 
#           Is called as a Global Variable 
#LOCAL -  Variable that can be used in a particular block of code and 
#           can be repeated again is called as a local variable 


x = 10 



global ABC

ABC = 10 

def abc():
    print(x)
    print(ABC)



