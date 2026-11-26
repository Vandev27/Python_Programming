#Print the maximum frequency element from given list

list_data = [10, 20, 10, 20, 10]

print("Actual list element is: ")
for i in range(len(list_data)):
    print(list_data[i],end=" ")

ele_count =0
count = 0

for i in range(len(list_data)-1):
    visited = 0
    for k in range(i):
        if(list_data[i] == list_data[k]):
            visited = 1
            break
    if(visited):
        continue
    count = 0
    for j in range(len(list_data)):
        if(list_data[i] == list_data[j]):
            count += 1
    
    #Find the maximum frequency
    if(count > ele_count):
        ele_count = count
        ele = list_data[i]

print("\nMaximum frequecy element: ",ele)
print("Occurs Time: ",ele_count)