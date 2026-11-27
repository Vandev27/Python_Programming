#Find the Repeated Element From Given List.

list_data = []

size = int(input("Enter the size of list: "))

for i in range(size):
    ele = int(input("Enter the element of list: "))
    list_data.append(ele)


for i in range(len(list_data)):
    for j in range(i+1,len(list_data)):
        if list_data[i] == list_data[j]:
            print("Repeated element in list: ",list_data[i])