# Take input(3 digit) from user & print given number into reverse Order without using loop
num = int(input("Enter a 3-digit number: "))
print("The actual value of given number is:",num)

first = num%10
second = (num/100)%10
third = num/10

rev_num = third*100 + second*10 + first*1

print("The reverse value is: ",rev_num)