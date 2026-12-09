#Take a 3-digit number and print the sum of its digits (without loops).

num = int(input("Enter any three digit number: "))

first = num//100
print(first)
mid = (num//10)%10
print(mid)
last = num%10
print(last)

sum = first+mid+last
print("Sum of three digit number is: ",sum)