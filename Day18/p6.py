#Multiple Inheritance
class College:
    cid,cname = None,None

class Student:
    id,name,fees = None,None,None

class Marks:
    p,c,m = None,None,None
       

class Result(Marks,Student,College):
    def __init__(self,cid,id,name,fees,cname,p,c,m):
        super().__init__()
        self.cid = cid
        self.cname = cname
        self.id = id
        self.name = name
        self.fees = fees
        self.p = p
        self.c = c
        self.m = m

    def getTotal(self):
        self.Total = self.p + self.c + self.m

    def per(self):
        self.percentage = self.Total//3

    def displayResultData(self):
        print("College id is:",self.cid)
        print("College name is:",self.cname)
        print("Student Id is:",self.id)
        print("Student name is:",self.name)
        print("Student fees is:",self.fees)
        print("Sstudent Phy marks is:",self.p)
        print("Student Chem marks is:",self.c)
        print("Student Maths marks is:",self.m)
        print("Student Percentage is:",self.percentage)


obj = Result(1,"SAIMS",101,"Mahi",10000.500,55,66,34)
obj.getTotal()
obj.per()
obj.displayResultData()