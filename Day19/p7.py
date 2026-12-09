def counter():
    count = 0
    def increment():
        nonlocal count
        count = count + 1
        print("Count:", count)
    return increment

inc = counter()

inc()
inc()
inc()

inc1 = counter()
inc1()

#print(inc1())
#print(counter())