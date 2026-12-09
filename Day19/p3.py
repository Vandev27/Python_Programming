#Check given number is even or odd using class

class Check:
    def getData(self,num):
        self.num = num
    def checkData(self):
        if self.num%2 == 0:
            print("Given number is even")
        else:
            print("Given number is odd")

call = Check()
call.getData(11)
call.checkData()