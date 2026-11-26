# Sum of 1st,3rd and last digit number from 5 digit input number
num = int(input("Enter any 5 digit number: "))

first = num%10 
last = num//10000
mid = (num//100)%10

print(first)
print(mid)
print(last)

sum = first+mid+last

print("The sum of first,third and last digit is: ",sum)