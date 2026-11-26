tuple_data = (11, 22, 33, 44, 55)

print(tuple_data)

#Type casting: Tuple convert into list
l_data = list(tuple_data)

l_data[3] = 500

#Convert list in tuple
tuple_data = tuple(l_data)
print(tuple_data)