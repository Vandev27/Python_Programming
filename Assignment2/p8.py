#Find the greatest digit from given number
num = int(input("Enter any number: "))

value = 0
while num != 0 :
    digit = num % 10
    if digit > value :
        value = digit
    num = num//10

print("The greater digit is: ",value)
