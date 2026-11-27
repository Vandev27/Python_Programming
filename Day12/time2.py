import time

etime = time.time()
print(etime)

ltime = time.localtime(etime)
print(ltime)

print(time.gmtime())