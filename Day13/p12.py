print("Before Invoked:")
try:

    l = [10,20,30,40,50]
    print("l[2]:",l[2]) 
    print("l[6]:",l[6]) 

except IndexError:
    print("Index Out of range")

finally:
    print("After Invoked")