#Insert element at specific position

list_data = [10, 20, 10, 20, 10]
print(list_data)

index = int(input("Enter indexing to change element on this position: "))

found = 0
for i in range(len(list_data)):
    if(i == index):
        ele = int(input("Enter element to replace on this position: "))
        list_data[i] = ele
        found = 1

if(found == 0):
    print("Indexing not found: ")
else:
    print("Element successfully replace")
    print("After change list data element: ")
    print(list_data)