# Swapping of two variables without using 3rd variable & use Arithmetic Operator
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

print("The number 1 before swapping is: ",num1)
print("The number 2 before swapping is: ",num2)

num1 = num1+num2
num2 = num1-num2
num1 = num1-num2

print("The number 1 after swapping is: ",num1)
print("The number 2 after swapping is: ",num2)