#List of Dictionary
std1 = {"id":101,"name":"Mahi","sal":10000.500}
std2 = {"id":102,"name":"Chiku","sal":11000.500}
std3 = {"id":103,"name":"Piku","sal":12000.500}

std = [std1,std2,std3]

for i in range(len(std)):
    for key in std[i]:
        print(std[i][key],end=" ")
    print()