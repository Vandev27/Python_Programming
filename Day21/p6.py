#Synchronization

import threading

balance = 0
lock = threading.Lock()
def deposit():
    global balance
    for i in range(100000):
        print(i)
        with lock:
            balance += 1

t1 = threading.Thread(target=deposit)
t2 = threading.Thread(target=deposit)

t1.start()
t2.start()

t1.join()
t2.join()

print("Final balance",balance)