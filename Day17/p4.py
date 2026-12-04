#Memory management
class Employee:
    eno,enm = None,None
    def getDetails(self,eno,enm):
        self.eno = eno
        self.enm = enm
    def showDetails(self):
        print("Id is :",self.eno)
        print("Name is :",self.enm)

obj1 = Employee() 
obj1.getDetails(101,"Mahi")
obj1.showDetails()

obj1.eno = 500
obj1.enm = "miki" #Data Member not secure because access outside the class
obj1.showDetails()