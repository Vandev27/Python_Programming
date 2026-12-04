class Addition():
    def getData(self,a,b):
        self.x = a
        self.y = b
    
    def addData(self):
        self.z = self.x + self.y

    def showData(self):
        print("The value of x is:",self.x)
        print("The value of y is:",self.y)
        print("The value of z is:",self.z)
        
d = Addition()
d.getData(22,34)
d.addData()
d.showData()
