#Print Odd Element From Given List

list_data = []

size = int(input("Enter the sixe of element contain in list: "))

for i in range(0,size):
    ele = int(input("Enter the element: "))
    list_data.append(ele)

for i in range(len(list_data)):
    if list_data[i]%2 != 0:
        print(list_data[i],end=" ")

print()