#What is the output of int("10") + float("2.5") and str(10) + "5" ? Explain type casting.

value = int("10") + float("2.5") and str(10) + "5"
print(value) #Output = 105

'''
Type casting

Type casting means converting a value from one data type to another. Python has two kinds:

1. Explicit casting (you do it, using functions)

Function	Convertsto	        Example	                    Result
int()	    integer	    int("10"),     int(3.9)	      10, 3 (decimal part is cut off)
float()	    float	    float("2.5"),  float(4)	      2.5, 4.0
str()	    string	    str(10)	                       "10"
bool()	    boolean	    bool(0),       bool("hi")	  False, True

2. Implicit casting (Python does it automatically)

When you mix int and float, Python promotes the int to float so no precision is lost:

python
print(5 + 2.0)   # 7.0

Python never does this automatically between numbers and strings. This line gives an error:

python
print(10 + "5")   # TypeError: unsupported operand type(s)

You must cast explicitly: 10 + int("5") gives 15, or str(10) + "5" gives "105".

Things to watch out for

int("2.5") raises a ValueError. Go through float first: int(float("2.5")) gives 2.
int("abc") also raises a ValueError, because the text is not a valid number.
input() always returns a string, which is exactly why your temperature program needed float(input(...)).
'''