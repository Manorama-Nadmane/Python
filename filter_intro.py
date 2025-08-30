# Filter out Even Numbers 
# Square the list of even numbers 
# Addition of All Squared Numbers 
from functools import reduce

data =  [7,11,18,4,91,93,45,2,6,15,
        20,99,98,96,76,44,54,64,24,
        78,39,35,79,92,75,101,999,
        501,251,1111]

def is_even(n):
    return n % 2 == 0

def square(n):
    return n * n

def add(x,y):
    return x + y 

even_numbers = filter(is_even , data)

squared_numbers = map(square,even_numbers)

result = reduce(add,squared_numbers)
print(result)


