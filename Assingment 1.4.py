# Q7. write a program which accept number from user and check 
# whether that number is positive or negative or zero 

No = int(input("Enter a number: "))
if No > 0:
    print("Number is Positive Number")
elif No < 0:
    print("Number is Negative Number")
else:
    print("Zero")

# Q8. Write a program which contains one function that accept one 
# number from user and returns true if number is divisible by 5 
# otherwise false 

def is_Divisible_By_5(No):
    if No % 5 == 0:
        return True
    else:
        return False
Ans = is_Divisible_By_5(23)
print(Ans)
