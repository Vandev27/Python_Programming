def check():
    num = int(input("Enter any number: "))
    count = 0
    for i in range(1,num+1):
        if num%i == 0:
            count += 1
    if count == 2:
        return True
    else:
        return False

res = check()
if res == True:
    print("Given number is prime")
else:
    print("Given number is not prime")
        