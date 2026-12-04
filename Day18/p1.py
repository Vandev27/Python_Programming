class A:
    def __init__(self):
        print("A Class Default Constructor Invoked: ")

class B(A):
    def __init__(self):
        super().__init__()
        print("B Class Default Constructor Invoked: ")

obj = B() #Create child class object

'''
Note : Above concept is known as Super Constructor 
     : Super Constructor : Call parent class constructor from child class
'''