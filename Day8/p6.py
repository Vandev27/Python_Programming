#Find the maximum element from given list
list_data = [19,13,22,5,17,55,23,65,29,32]

max = list_data[0]

print("List element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")
    if(max < list_data[i]):
        max = list_data[i]

print("\nMaximum List element is: ",max)