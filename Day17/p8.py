class A:
    def __int__(self):
        print("A class Default Constructor Invoked: ")

class B(A):
    def __init__(self):
        print("B class Default Constructor Invoked: ")

obj = B() #Create child class object

'''
Output:
B class Default Constructor Invoked: 
'''