#Write a program to Accept 2 Numbers from User and perform 
#Addition
#Subtraction
#Multiplication
#Division


print("Enter the First Number")
no1=int(input())

print("Enter the Second Number")
no2=int(input())

#Addition
def Addition(no1,no2):
    ans = no1 + no2
    return ans
sum=Addition(no1,no2)
print("Addition of Two Numbers :",sum)

#Subtraction
def Subtraction (no1,no2):
    ans = no1 - no2
    return ans
sub=Subtraction(no1,no2)
print("Subtraction of Two Numbers :",sub)

#Multiplication
def Multiplication(no1,no2):
    ans = no1 * no2 
    return ans
multi = Multiplication(no1,no2) 
print("Multiplication of Two Numbers :",multi)

#Division
def Division(no1,no2):
    ans = no1 / no2
    return ans
div = Division(no1,no2)
print("Division of Two Numbers :",div)

        