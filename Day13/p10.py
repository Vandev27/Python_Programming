
try:
    import m1
    print("x = ",x) 

    l = [10,20,30,40,50]
    print("l[2]:",l[2]) #30
    print("l[6]:",l[6]) #IndexError: list index out of range


    d = {'eno':101, 'enm':"Mahi"}
    print("name:",d[enm])#Mahi
    print("name:",d[enm1])#NameError: name 'enm1' is not defined

except Exception:
    print("Exception:",Exception)