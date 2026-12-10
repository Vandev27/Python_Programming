import re
text = "Python 123 Java 456"

print(re.findall(r"\d",text))
print(re.findall(r"\D",text))
print(re.findall(r"\w",text))
print(re.findall(r"\s",text))