class A:
    def hello(self):
        print("A Class Hello Invoked: ")

class B(A):
    def wish(self):
        print("B Class Wish Invoked: ")

obj = B() #Create child class object

obj.wish()
obj.hello()

ob = A()
ob.hello()
ob.wish() #Parent Class object can not access child class properties and behaviour