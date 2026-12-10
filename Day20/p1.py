#With Decorator

def my_decorator(func):
    def wrapper():
        print("Before Function Execution")
        func()
        print("After Function Execution")
    return wrapper

@my_decorator
def welcome():
    print("Welcome to Python")

@my_decorator
def hello():
    print("Hello World...")

welcome()
hello()