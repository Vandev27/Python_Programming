def check(num):
    count = 0
    for i in range(1,num+1):
        if (num%i == 0):
            count += 1
    if(count == 2):
        print("Given number is prime")
    else:
        print("Given number is not prime")

n = int(input("Enter any number: "))
check(n)