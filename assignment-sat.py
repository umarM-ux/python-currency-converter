# number1
#  Write a program that:
# -Asks the user for two numbers
# -Divides the first by the second
# -Handles:
#  Division by zero
#  Invalid input (letters instead of numbers)

try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    result = num1 / num2
except ZeroDivisionError as error:
    print(error, "Error, you cannot divide by zero")
except ValueError as error:
    print(error, "Please enter a valid number")
else:
      print(result)

# number2
# Write a program that:
#  -Asks the user for their age
#  -Converts the input to an integer
#  -Uses try / except to handle invalid input
#  -Prints a friendly error message if input is not a number

try:
    age = int(input("Enter your age: "))
except ValueError as error:
    print(error, "please that is not a valid age. ")
else:
      print(f"Your age is {age} ")

# number3
# . Write a program that:
#  -Reads and prints everything inside names.txt
#  -Handles the error if the file does not exist

our_file = "names.txt"
try:
    with open(our_file, "r") as file:
        contents = file.read()
        print(contents)
except FileNotFoundError as error:
    print(error, "This file can not be found") 