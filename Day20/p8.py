import re
text = "Python is easy"
result = re.search(r"Python",text)
print(result)

result = re.search(r"python",text)
print(result)

result = re.search(r"Hello",text)
print(result)

result = re.search(r"t",text)
print(result)