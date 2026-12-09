#With Decorator

def my_decorator(func):
    def wrapper():
        print("Before Function Execution")
        func()
        print("After Function Execution")
    return wrapper

def welcome():
    print("Welcome to Python")

def hello():
    print("Hello World...")

result = my_decorator(welcome)
result()

result = my_decorator(hello)
result()