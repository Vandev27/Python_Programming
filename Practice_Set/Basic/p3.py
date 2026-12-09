#Convert Celsius to Fahrenheit and Fahrenheit to Celsius.

def convert(num,value):
    if num == True:
        f = (num*1.8)+32
        print("The temperature in farheniet is:",round(f,2))
    else:
        c = (num-32)*(5/9)
        print("The temperature in degree celcius is:",round(c,2))       


print("Choose 1 for converting degree celcius to farehniet")
print("Choose 2 for converting farehniet to degree celcius ")

inp = int(input())

if inp == 1:
    num = float(input("Enter the tempreature in degree celcius: "))
    value = True
    convert(num,value)
elif inp == 2:
    num = float(input("Enter the tempreature in farheniet: "))
    value = False
    convert(num,value)
else:
    print("Invalid choice!!")