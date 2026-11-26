#Print given list elements is sorted or not

list_data = [10, 20, 30, 40, 50]
#list_data = [10, 50, 30, 40, 20]

print("Actual lsit element is: ")
for i in range(len(list_data)):
    print(list_data[i],end =" ")

sorted = False
for i in range(len(list_data)-1):
    if(list_data[i] > list_data[i+1]):
        sorted = True
        break

if(sorted == False):
    print("\nGiven list element is sorted")
else:
    print("\nGiven list element is unsorted")