def fact(num):
    f = 1
    for i in range(1,num+1):
        f = f*i
    print("Factorial is:",f)

n = int(input("Enter any number: "))
fact(n)