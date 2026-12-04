class Demo:
    "This is my first oops class"
    def hello(self):
        print("Hello World..")

obj = Demo()
obj.hello()

print("Information about class Demo")
print("Doc String",Demo.__doc__)
print("Class Name",Demo.__name__)
print("Base class",Demo.__base__)
print("Module Name",Demo.__module__)
print("Info. Dictionary",Demo.__dict__)

'''
print("Inforamtion about int class) It is inbuild function
'''