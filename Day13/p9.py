try:
    print("Before function invoked: ")
    import random
    import m1 #ModuleNotFoundError: No module named 'm1'. Did you mean: 'p1'?   
    print("Module imported successfully..")
except:
    print("Module not found plz check and import correct module")

print("After function invoked: ")