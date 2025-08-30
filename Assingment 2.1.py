# Q1. Write a Python program to convert temperatures to and from Celsius and Fahrenheit. 
#[ Formula : c/5 = f-32/9 ] 
def celsius_to_fahrenheit(celsius):
  print("Converts Celsius to Fahrenheit:")
  fahrenheit = (celsius * 9/5) + 32
  return fahrenheit

def fahrenheit_to_celsius(fahrenheit):
   print("Converts Fahrenheit to Celsius:")
   celsius = (fahrenheit - 32) * 5/9
   return celsius
 
# # Get input from the user
# choice = input("Enter 'C' to convert to Celsius or 'F' to convert to Fahrenheit: ").upper()
# if choice == 'C':
#     fahrenheit = int(input("Enter temperature in Fahrenheit: "))
#     celsius = fahrenheit_to_celsius(fahrenheit)
#     print(f"{fahrenheit}°F is equal to {celsius:.2f}°C")
# elif choice == 'F':
#     celsius = int(input("Enter temperature in Celsius: "))
#     fahrenheit = celsius_to_fahrenheit(celsius)
#     print(f"{celsius}°C is equal to {fahrenheit:.2f}°F")
# else:
#     print("Invalid input. Please enter 'C' or 'F'.")
    