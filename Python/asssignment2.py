"""Tname = input("Enter your name")
Age = input("Enter your age")
City = input("Enter your city")
print(Tname)
print(Age)
print(City)
print("My name is", Tname, "i am", Age, "years old and i live in the city of", City)"""

x = 10
y = 20
x, y = y, x
print("x =", y)
print("y =", x)

first_number = int(input("Enter the first number: "))
secnd_number = int(input("Enter the second number: "))
sum = first_number + secnd_number
difference = first_number - secnd_number
product = first_number * secnd_number
quotient = first_number / secnd_number
print(sum)
print(difference)
print(product)  
print(quotient)

user_input = input("Enter a string: ")
uppercase_string = user_input.upper()
print("uppercase version:", uppercase_string)