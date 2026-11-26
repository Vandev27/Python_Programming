list_data = []

size = int(input("Enter total no of element stores in list: "))

#Input
for i in range(0,size):
    ele = input("Enter list elements: ")
    list_data.append(ele)

#Fetch data from list one by one using for loop

print("List element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")

print()