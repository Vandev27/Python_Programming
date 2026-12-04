#Multiple Inheritance
class College:
    def getCollege(self,cid,cname):
        self.cid = cid
        self.cname = cname

class Student:
    def getStudents(self,id,name,fees):
        self.id = id
        self.name = name
        self.fees = fees

class Marks:
    def getMarks(self,p,c,m):
        self.p = p
        self.c = c
        self.m = m

class Result(Marks,Student,College):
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


obj = Result()
obj.getCollege(1,"SAIMS")
obj.getStudents(101,"Mahi",10000.500)
obj.getMarks(55,66,34)
obj.getTotal()
obj.per()
obj.displayResultData()