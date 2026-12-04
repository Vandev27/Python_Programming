class Shape:
    def area():
        pass

class Rectangle(Shape):
    def __init__(self,len,wid):
        self.len =len
        self.wid = wid

    def area(self):
        self.area = self.len*self.wid
        return self.area

class Triangle(Shape):
    def __init__(self,base,hie):
        self.base =base
        self.hie = hie

    def area(self):
        self.area = (self.base*self.hie)/2
        return self.area

class Square(Shape):
    def __init__(self,side):
        self.side =side

    def area(self):
        self.area = self.side**2
        return self.area

shape : Shape

shape = Rectangle(10,15)
print("Area of Rectange is:",shape.area())

shape = Triangle(5,2)
print("Area of Triangle is:",shape.area())

shape = Square(6)
print("Area of Square is:",shape.area())

'''
print(shape.area())
 print(shape.area())
          ~~~~~~~~~~^^
TypeError: 'int' object is not callable
Har baar value ko overright kar raha hai toh last me dusri value ko search kar raha hai isiliye delete kar deta hai vo jo 
data last me tha usko
'''