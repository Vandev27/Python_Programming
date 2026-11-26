#Print the list element into descending order
list_data = [19,13,22,5,17,55,23,65,29,32]

print("Actual list element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")

#Ascending order
for i in range(len(list_data)):
    for j in range(i+1,len(list_data)):
        if(list_data[i] < list_data[j]):
            temp = list_data[i]
            list_data[i] = list_data[j]
            list_data[j] = temp

print("\nAscending order list element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")

print()