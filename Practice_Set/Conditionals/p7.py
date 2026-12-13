#Check whether a triangle is equilateral, isosceles or scalene.
print("Give the sides of triangle")
first = int(input("Give the first side of triangle: "))
second = int(input("Give the second side of triangle: "))
third = int(input("Give the third side of triangle: "))

if first == second == third:
    print("The triangle is Equilateral")
elif (first == second != third) or (first == third != second):
    print("The triangle is Isosceles")
elif first != second != third:
    print("The triangle is Scalene")