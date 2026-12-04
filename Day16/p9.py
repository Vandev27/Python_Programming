#Addition of two variable using getter and setter
class Demo:
    x = 0
    y = 0
    z = 0
    def getX(self):
        return self.x

    def getY(self):
        return self.y

    def getZ(self):
        return self.z

    def setX(self,x):
        self.x = x

    def setY(self,y):
        self.y = y 

    def setZ(self,z):
        self.z = z
    
    def addData(self):
        self.z = self.x + self.y

d = Demo()
d.setX(10)
d.setY(10)
d.addData()

print("Value of x is:",d.getX())
print("Value of y is:",d.getY())
print("Value of z is:",d.getZ())