#Find the First two MAximum & First Two Minimum Element From Gven List

list_data = []

size = int(input("Enter size of element store in list: "))

for i in range(size):
    ele = int(input("Enter the value of elements present in list: "))
    list_data.append(ele)

for i in range(len(list_data)):
    for j in range(i+1,len(list_data)):
        if list_data[i] > list_data[j]:
            temp = list_data[i]
            list_data[i] = list_data[j]
            list_data[j] = temp

print("The first two minimum element from given list: ")
for i in range(0,2):
    print(list_data[i])


print("The first two maximum element from given list: ")
for i in range(len(list_data)-1,len(list_data)-3,-1):
    print(list_data[i])