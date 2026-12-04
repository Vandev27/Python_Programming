class Demo:
    def getData(self):
        self.x = 10
    def showData(self):
       # print("Value of x is:",x) NameError: name 'x' is not defined.
       print("Value of x is",self.x)

d = Demo()
d.getData()
d.showData()

#Self : self keyword represent current class object data