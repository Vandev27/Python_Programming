#Find the minimum element from given list
list_data = [19,13,22,5,17,55,23,65,29,32]

min = list_data[0]

print("List element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")
    if(min > list_data[i]):
        min = list_data[i]

print("\nMinimum List element is: ",min)