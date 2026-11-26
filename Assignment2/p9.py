#Print second and fourth digit from 5 digit input number and find the lowest digit betwwn this two digit
num = int(input("Enter any 5 digit number: "))

count = 0
a = 0
b = 0
while num!=0:
    digit = num%10
    count = count + 1
    print(count)
    if count == 2:
        a = digit
    if count == 4:
        b = digit
num = num//10

if a<b:
    print("The lowest number is:",a)
else:
    print("The lowest number is:",b)

#Execute nahi ho paa raha hai