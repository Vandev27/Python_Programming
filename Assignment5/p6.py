'''
Check Divisble by 5 element from Given List if element found then change current Value * 3
Ex : Input : 10,21,23,44,45,65,7,100,27,55
Output : 30,21,23,44,135,195,7,300,27,165
'''

list_data = []

size = int(input("Enter size of list: "))

for i in range(size):
    ele = int(input("Enter the element of list: "))
    list_data.append(ele)

for i in range(len(list_data)):
    if list_data[i]%5 == 0:
        list_data[i] = list_data[i]*3

for i in range(len(list_data)):
    print(list_data[i],end=" ")