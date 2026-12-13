#Check whether a character is a vowel or a consonant

def check(char):
    if char == 'A'or char == 'E'or char =="I" or char =="O" or char =="U":
        print("The given character is vowel")
    elif char == 'a'or char == 'e'or char =="i" or char =="o" or char =="u":
        print("The given character is vowel")
    else:
        print("The given character is consonant")

char = input("Enter any Alphabet: ")

if ((char >= 'A' and char <= 'Z') or (char >= 'a' and char <= 'z')) and (len(char) == 1):
    check(char)
else:
    print("Invalid character printed")