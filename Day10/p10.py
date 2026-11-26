#List of Dictionary
std = [{"id":101,"name":"Mahi","sal":10000.500},
       {"id":102,"name":"Chiku","sal":11000.500},
       {"id":103,"name":"Piku","sal":12000.500}]


for i in range(len(std)):
    for key in std[i]:
        print(std[i][key],end=" : ")
    print()