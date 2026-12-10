import re
text = "Python is easy"
result = re.match("Python",text)
print(result)

if(result):
    print("Pattern is Matched: ")
else:
    print("Pattern is not matched: ")