#Find the Average of List Elements
list_data =[]

size = int(input("Enter the size of elements in list: "))

for i in range(size):
    ele = int(input("Enter the element of present in list: "))
    list_data.append(ele)

sum = 0
for i in range(len(list_data)):
    sum = sum + list_data[i]

avg = sum/(len(list_data))
print("Average of elements present in list:",avg)
