# Q3. Write a program which contains one function named as ChkNum() 
#Which accept one parameter as number If number is even it should 
#display "Even Number " otherwise display "Odd Number " on Console 
def ChkNum():
    number = int(input())

    if number % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

# Q4. Write a program which contains one function named as Add() which 
# accepts two numbers from user and return addition of that two 
# numbers 

x = int(input())
y = int(input())
def Add(x, y):
    print("Enetr First Number")
    print("Enter Second Number")
    Ans = x + y
    return Ans
    
Summation = Add(x,y)
print("Addition of the above is")
print(Summation)
