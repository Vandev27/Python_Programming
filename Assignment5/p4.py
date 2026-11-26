#Sum of Even Element From Given List

list_data = []

size = int(input("Enter the size of element store in list: "))

for i in range(size):
    ele = int(input("Enter number store in list: "))
    list_data.append(ele)

sum = 0
for i in range(len(list_data)):
    if list_data[i]%2 == 0:
        sum = sum + list_data[i]

print("Sum of even numbers from list: ",sum)
