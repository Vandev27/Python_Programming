class College:
    def __init__(self,cid,cname):
        self.cid = cid
        self.cname = cname

class Student(College):
    def __init__(self,id,name,fees,cid,cname):
        super().__init__(cid,cname)
        self.id = id
        self.name = name
        self.fees = fees

class Display(Student):
    def __init__(self,id,name,fees,cid,cname):
        super().__init__(id,name,fees,cid,cname)

    def displayStudents(self):
        print("College id is:",self.cid)
        print("College name is:",self.name)
        print("Student Id is:",self.id)
        print("Student name is:",self.name)
        print("Student fees is:",self.fees)

obj = Display(101,"Miki",110000,1,"SAIMS")
obj.displayStudents()