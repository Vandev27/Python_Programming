import m2

print(m2.x)
print(m2.y)

m2.show()
m2.wish()

m2.add(11,22)

res = m2.fact(7)
print("Factorial is:",res)

result = m2.check(9)
if result == True:
    print("Given number is Even: ")
else:
    print("Given number is Odd: ")