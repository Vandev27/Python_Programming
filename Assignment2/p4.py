#Find the x to the power y without using exponential operator using loop x=5 & y=4 =>625
num = int(input("Enter the number: "))
exp = int(input("Enter the expoential value: "))
val = 1

for i in range(1,exp+1):
    val = val*num

print("Exponential value is: ",val)