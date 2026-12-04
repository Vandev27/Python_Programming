class College:
    def __init__(self):
        self.cid = 1
        self.cname = "SAIMS"

class Student(College):
    def __init__(self):
        super().__init__()
        self.id = 101
        self.name = "Mahi"
        self.fees = 10000.500

class Display(Student):
    def __init__(self):
        super().__init__()

    def displayStudents(self):
        print("College id is:",self.cid)
        print("College name is:",self.name)
        print("Student Id is:",self.id)
        print("Student name is:",self.name)
        print("Student fees is:",self.fees)

obj = Display()
obj.displayStudents()