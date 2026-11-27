import os

path = os.getcwd()
print("path:",path)

os.mkdir("mydata") # Make directory
print("path:", path)

os.chdir("mydata")
path = os.getcwd()
print("path",path)
