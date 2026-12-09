#Check given number is even or odd using class

class Check:
    def check(self,num):
        self.num = num
        if num%2 == 0:
            print("Given number is even")
        else:
            print("Given number is odd")

call = Check()
call.check(11)
call.check(12)