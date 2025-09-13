def add(a, b):
  return a+b
def subtract(a, b):
  return a-b
def multiply (a, b):
  return a*b
def divide(a, b):
  return a/b

print("Simple Calculator")
print("choose operation: +-*/")

while True:
  choice = input("Enter operation (+, -, *, /) or 'q' to quite: ")

  if choice == 'q':
    print("Exiting the calculator program.")
    break

  num1 = float(input("Enter first number: "))
  num2 = float(input("Enter second number: "))

  if choice == '+':
    print(f"{num1} + {num2} = {add(num1, num2)}")
  elif choice == '-':
    print(f"{num1} - {num2} = {subtract(num1, num2)}")
  elif choice == '*':
    print(f"{num1} * {num2} = {multiply(num1, num2)}")
  elif choice == '/':
    if num2 != 0:
      print(f"{num1} / {num2} = {divide(num1, num2)}")
    else:
      print("Error: Division by zero is not allowed.")
  else:
    print("Invalid operation: Please choose from +, -, *, /.")
# Simple calculator program