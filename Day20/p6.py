#Create your own iterator class
class MyNumbers:
    def __init__(self,start,end):
        print("Constructor Invoked")
        self.start = start
        self.end = end

    def __iter__(self):
        print("Iter Invoked: ")
        return self
    
    def __next__(self):
        print("Next INvoked: ")
        if self.start <= self.end:
            value = self.start
            self.start += 1
            return value
        else:
            raise StopIteration

obj = MyNumbers(1,5)
'''
print(obj)
print(next(obj))
'''
for i in obj:
    print(i)