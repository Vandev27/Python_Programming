class Employee:
    def getDetails(self,eno,enm):
        self.__eno = eno
        self.__enm = enm
    def showDetails(self):
        print("Id is :",self.__eno)
        print("Name is :",self.__enm)

obj1 = Employee() 
obj1.getDetails(101,"Mahi")
obj1.showDetails()

obj1.__eno = 500
obj1.__enm = "miki" #Cannot Show Error: But Data not assign in private variable 
obj1.showDetails()

'''
Id is : 101
Name is : Mahi
Id is : 101
Name is : Mahi
'''