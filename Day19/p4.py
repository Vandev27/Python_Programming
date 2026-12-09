def outer():
    msg = "Hello Students..."
    def inner():
        print(msg)
    inner()

outer()
#inner() : Error = Can not access directly outside the function