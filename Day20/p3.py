list_data = [11,22,33,44,55]

'''
Iterable

for i in range(len(list_data)):
    print(list_data[i],end=" ")

print()

'''

#Iterator 
res = iter(list_data)
print("Result is: ",res)
print(type(res))