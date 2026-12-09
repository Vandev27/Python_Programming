def outer():
    msg = "Hello Students..."
    def inner():
        print(msg)
    return inner

res = outer()
print(type(res))
res()