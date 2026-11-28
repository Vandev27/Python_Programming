print("Before Function InvokD:")

'''
data = "10"
num = int(data)
print(num)

data = "TEN"
num = int(data) #ValueError: invalid literal for int() with base 10: 'TEN'
print(num)
'''

def demo(a,b):
    print("Demo function Invoked")

demo(11,22)
demo(10) #TypeError: demo() missing 1 required positional argument: 'b'

print("After Function Invoked")