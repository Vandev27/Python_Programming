print("Choose 1 for shape rectangle")
print("Choose 2 for shape circle")
inp = int(input())

if inp == 1:
    l = int(input("The length of rectangle is: "))
    b = int(input("The breadth of rectangle is: "))
    print("The area of rectangle is:",l*b)
    print("The perimeter of rectangle is :",2*(l+b))
elif inp == 2:
    r = int(input("The radius of circle is: "))
    print("The area of circle is: ",round(3.14*r*r,2))
    print("The circumference of circle is: ",round(2*3.14*r,2))
else:
    print("Invalid Choices!!")