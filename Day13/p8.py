
try:
    print("x = ",x) 
except NameError:
    print("Variable Not define: ")

try:
    l = [10,20,30,40,50]
    print("l[2]:",l[2]) #30
    print("l[6]:",l[6]) #IndexError: list index out of range
except IndexError:
    print("Out Of range indexing")

try:
    d = {'eno':101, 'enm':"Mahi"}
    print("name:",d[enm])#Mahi
    print("name:",d[enm1])#NameError: name 'enm1' is not define
except KeyError:
    print("Key Error can not find key")