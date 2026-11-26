# Check given number is armstrong or not for n number of digits
num = int(input("Enter the num: "))
temp = num
count = 0
arm = 0

while(num!=0):
    count = count + 1
    num = num//10

num = temp

for i in range(0,count):
    arm = arm + ((temp%10)**count)
    print(arm)
    temp = temp//10

if(num == arm):
    print("Given number is armstrong")
else:
    print("Given number is not armstrong")