#Setter & Getter methods
#Setter : It is used to set value to class parameter
#Getter : It is used to get value to class parameter

#No. of class parameter == No. of getter & setter parameter

#Getter Method : getVariable(self):return self.variable
#Setter Method : setVariable(self, variable): self.variable = variable

class Demo:
    x = 0
    def getX(self):
        return self.x

    def setX(self,x):
        self.x = x

d = Demo()
d.setX(10)
print("Value of x is: ",d.getX())