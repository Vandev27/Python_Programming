class Addition():
    def getData(self):
        self.x = int(input("Enter the value of x: "))
        self.y = int(input("Enter the value of y: "))
    
    def addData(self):
        self.z = self.x + self.y

    def showData(self):
        print("The value of x is:",self.x)
        print("The value of y is:",self.y)
        print("The value of z is:",self.z)
        
d = Addition()
d.getData()
d.addData()
d.showData()
