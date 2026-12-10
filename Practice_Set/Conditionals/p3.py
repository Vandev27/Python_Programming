#Build a grade calculator (marks to A, B, C, D, F).

math = float(input("Enter the marks of maths: "))
sci = float(input("Enter the marks of science: "))
eng = float(input("Enter the marks of english: "))
hin = float(input("Enter the marks of hindi: "))

per = ((math+sci+eng+hin)/400)*100
print(per)

if per>90 and per<100:
    print("Grade = A")
elif per>80 and per<90:
    print("Grade = B")
elif per>70 and per<80:
    print("Grade = C")
elif per>60 and per<50:
    print("Grade = D")
elif per>50 and per<40:
    print("Grade E")
elif per>40 and per<0:
    print("Grade F")