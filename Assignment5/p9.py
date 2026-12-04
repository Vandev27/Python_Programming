#Print Unique Element from Given List(cannot repeated elment)

list_data = []

size = int(input("Enter the size of list: "))

for i in range(size):
    ele = int(input("Enter the elements value: "))
    list_data.append(ele)

for i in range(0,len(list_data)):
    unique = True
    for j in range(i+1,len(list_data)):
        if list_data[i] == list_data[j]:
            del (list_data[j])
            unique = False
    if unique == True:
        print("Unique element is:",list_data[i])


'''
//Logic Error
Enter the size of list: 5
Enter the elements value: 1
Enter the elements value: 2
Enter the elements value: 3
Enter the elements value: 1
Enter the elements value: 2
Unique element is: 3
Unique element is: 1
Unique element is: 2
'''