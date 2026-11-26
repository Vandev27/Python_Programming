# Swapping of two variable using 3rd variable
x=int(input("Enter the value of x : "))
y=int(input("Enter the value of y : "))

print("Before swap value of x is : ",x)
print("Before swap value of y is : ",y)

#Logical Way
z = x
x = y
y = z

print("After swap value of x is :",x)
print("After swap value of y is :",y)