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

rec = Rectangle(10,15)
tri = Triangle(5,2)
sq = Square(6)

print("Area of Rectange is:",rec.area())
print("Area of Triangle is:",tri.area())
print("Area of Square is:",sq.area())