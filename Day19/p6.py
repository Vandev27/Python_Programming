def multiplier(x):
    def calculte(y):
        print("Multiply is:",x*y)
        return x*y
    return calculte

res = multiplier(5)
print(type(res))
result = res(8)
print("Result is :",result)