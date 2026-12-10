def login_required(func):
    def wrapper(username):
        if username == "admin":
            print("Login Succesffully")
            return func(username)
        else:
            print("Access Denied")
    return wrapper

@login_required
def dashboard(username):
    print("Welcome to dashboard:",username)

dashboard("admin")
dashboard("student")