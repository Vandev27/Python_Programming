import threading
def students(name):
    print("Student Name:",name)

t1 = threading.Thread(target=students, args=("Mahi",))
t2 = threading.Thread(target=students,args=("Chiku",))

t1.start()
t2.start()

t1.join()
t2.join()