class Student:
    def __init__(self):
        self.id = 101
        self.name = "mahi"
        self.fees = 10000.500

class Display(Student):
    def __init__(self):
        super().__init__()

    def displayStudents(self):
        print("Student Id is:",self.id)
        print("Student Name is:",self.name)
        print("Student Fees is:",self.fees)

obj = Display()
obj.displayStudents()
