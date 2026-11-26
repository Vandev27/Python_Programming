#print Even Indexing Element from Given List

list_data = []

size = int(input("Enter the toatal number of element stores in list"))

#Input
for i in range(0,size):
    ele = input("Enter list element: ")
    list_data.append(ele)

#Fetch data from list one by one using for loop

print("List at even position element is: ")
for i in range(1,len(list_data)+1):
    if i%2 == 0:
        print(i,":",list_data[i],end=", ")

print()
