#Sum of even numbers upto n numbers
num = int(input("Enter any number: "))
sum = 0

for i in range(0,num):
    if(i % 2 == 0):
        sum = sum+i
       # print(i)

print("Sum of given numbers: ",sum)