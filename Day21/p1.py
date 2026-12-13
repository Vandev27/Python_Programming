#Without Multi_Threading
import time
def task1():
    for i in range(5):
        print("Task 1 is: ",i)
        time.sleep(2)

def task2():
    for i in range(5):
        print("Task 2 is: ",i)
        time.sleep(3)

task1()
task2()

print("BYE...")