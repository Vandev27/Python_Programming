tuple_data = (11, 22, 33, 44, 55)

print(tuple_data)

#Print manually
print(tuple_data[0], end=" ")
print(tuple_data[1], end=" ")
print(tuple_data[2], end=" ")
print(tuple_data[3], end=" ")
print(tuple_data[4], end=" ")

print()
#Print using range function
for i in range(len(tuple_data)):
    print(tuple_data[i])