#Sum of Odd Indexing Element From Given List 

list_data = []

size = int(input("Enter the size of element in list: "))

#Input
for i in range(0,size):
    ele = input("Enter list element: ")
    list_data.append(ele)

#Output
for i in range(len(list_data)):
    if i%2 != 0:
        print(i,":",list_data[i],end=", ")

print()