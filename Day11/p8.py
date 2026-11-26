def check(num):
    count = 0
    for i in range(1,num+1):
        if num%i == 0:
            count += 1
    if count == 2:
        return True
    else:
        return False

n = int(input("Enter any number: "))
res = check(n)
if res == True:
    print("Given number is prime")
else:
    print("Given number is not prime")