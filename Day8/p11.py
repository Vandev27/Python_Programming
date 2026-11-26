#Search element from given list, if found then print element found otherwise element was not found in given list

list_data = [19,13,22,5,17,55,23,65,29,32]

print("Actual list element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")

ele = int(input("\nEnter search element"))
found = False

#Searching Logic
for i in range(len(list_data)):
    if(list_data[i] == ele):
        found = True
        break

if(found == True):
    print("Element found")
else:
    print("Element was not found in given list")