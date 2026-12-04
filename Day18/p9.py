#Method Overwriting : Whenever we want to create same method in multiple class using inheritance
#MRO : MEthod Resource Order

class A:
    def show(self):
        print("A Class Show Invoked: ")

class B:
    def show(self):
        print("B Class Show Invoked: ")

class C:
    def show(self):
        print("C Class Show Invoked: ")

class D(A,B,C):
    pass

obj = D()
obj.show()

print(D.mro()) #View MRO Search order