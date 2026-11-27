#Check Given List is Unique or Not

list_data = []

size = int(input("Enter the size of list: "))

for i in range(size):
    ele = int(input("Enter the element present in list: "))
    list_data.append(ele)

unique = True
for i in range(len(list_data)):
    for j in range(i+1, len(list_data)):
        if list_data[i] == list_data[j]:
            unique = False

if unique == True:
    print("Given list is unique")
else:
    print("Given list is not unique")