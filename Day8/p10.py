#Print the list element into reverse order
list_data = [19,13,22,5,17,55,23,65,29,32]

print("Actual list element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")

#Reverse logic
for i in range(len(list_data)//2):
    temp = list_data[i]
    list_data[i] = list_data[len(list_data)-1-i]
    list_data[len(list_data)-1-i] = temp

print("Reverse order list element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")