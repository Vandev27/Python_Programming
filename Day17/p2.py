#Memory management
class Employee:
    eno,enm = None,None
    def __init__(self):
        self.eno = 1
        self.enm = "Sonu"
    def getDetails(self,eno,enm):
        self.eno = eno
        self.enm = enm
    def showDetails(self):
        print("Id is :",self.eno)
        print("Name is :",self.enm)

obj1 = Employee(101,"Miki")#Error: Type Error, Controller search parameterized counstructor

obj1.showDetails()

obj1.getDetails(101,"Mahi")
obj1.showDetails()