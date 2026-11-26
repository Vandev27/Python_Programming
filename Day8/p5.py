#Sum of element from giren list
list_data = []
sum = 0

size = int(input("Enter total no of element stores in list: "))

#Input
for i in range(0,size):
    ele = int(input("Enter list elements: "))
    list_data.append(ele)

#Fetch data from list one by one using for loop

print("List element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")
    sum = sum + list_data[i]

print("\nSum of List element is: ",sum)