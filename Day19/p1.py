#Check given number is prime or not using class.

class Prime:
    num = None
    def prime(self,num):
        self.num = num
        count = 0
        for i in range(1,num+1):
            if num%i == 0:
                count = count + 1

        if count == 2:
            print("Given number is prime")
        else:
            print("Given number is not prime")


obj = Prime()
obj.prime(3)

