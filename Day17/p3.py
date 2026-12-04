#Memory management
class Employee:
    eno,enm = None,None
    def __init__(self,id,name):
        self.eno = id
        self.enm = name
    def getDetails(self,eno,enm):
        self.eno = eno
        self.enm = enm
    def showDetails(self):
        print("Id is :",self.eno)
        print("Name is :",self.enm)

obj1 = Employee() #TypeError = Controller search default constructor
obj1 = Employee(101,"Ram")

obj1.showDetails()

obj1.getDetails(101,"Mahi")
obj1.showDetails()