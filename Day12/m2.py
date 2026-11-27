x = 100
y = 200

def show():
    print("Show Invoked: ")

def wish():
    print("Wish invoked: ")

def add(a,b):
    print("Add is: ",(a+b))

def fact(num):
    f = 1
    for i in range(1,num+1):
        f = f*i
    
    return f


def check(num):
    if(num%2 == 0):
        return True
    else:
        return False