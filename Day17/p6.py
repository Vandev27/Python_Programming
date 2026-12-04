class Employee:
    __eno,__enm = None,None

    def getEno(self):
        return self.__eno

    def getEno(self):
        return self.__eno

    def setEno(self,eno):
        self.__eno = eno

    def setEnm(self,enm):
        self.__enm = enm

    def getDetails(self,eno,enm):
        self.__eno = eno
        self.__enm = enm
    def showDetails(self):
        print("Id is :",self.__eno)
        print("Name is :",self.__enm)

obj1 = Employee() 
obj1.getDetails(101,"Mahi")
obj1.showDetails()

obj1.setEno(500)
obj1.setEnm("Miki") 
obj1.showDetails()

'''
Id is : 101
Name is : Mahi
Id is : 500
Name is : Miki
'''