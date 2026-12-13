#With Multi_Threading
import time
import threading

def task1():
    for i in range(5):
        print("Task 1 is: ",i)
        time.sleep(2)
    print("Helllo Students...")

def task2():
    for i in range(5):
        print("Task 2 is: ",i)
        time.sleep(3)
    print("Hii Students...")

#Born state or New state
t1 = threading.Thread(target = task1)
t2 = threading.Thread(target = task2)

#Runnable State
t1.start()
t2.start()

t1.join()
t2.join()

print("BYE...")