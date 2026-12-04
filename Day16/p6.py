class Addition():
    x,y,z = 0,0,0 #Instance variable, declare within a class level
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

d.showData()

p = int(input("Enter the value of p: "))
q = int(input("Enter the value of q: "))
d.getData(p,q)
d.addData()
d.showData()
