std1 = {"id":101,"name":"Vanshika","sal":10000,"grades":9,
             "address":{
                "street_no":6,
                "area": "Kharcha",
                "city":"Indore"
             }
           }

std2 = {"id":102,"name":"Mahi","sal":9000,"grades":8,
             "address":{
                "street_no":1,
                "area": "MR-10",
                "city":"Indore"
             }
           }
        
std3 = {"id":103,"name":"Pari","sal":8000,"grades":9,
             "address":{
                "street_no":3,
                "area": "Kharcha",
                "city":"Indore"
             }
           }

std4 = {"id":104,"name":"Vanshu","sal":18000,"grades":9,
             "address":{
                "street_no":6,
                "area": "Kharcha",
                "city":"Indore"
             }
           }

std5 = {"id":105,"name":"Vansh","sal":8000,"grades":9,
             "address":{
                "street_no":6,
                "area": "Lav-Kush",
                "city":"Indore"
             }
           }

std6 = {"id":106,"name":"Priyanshu","sal":8000,"grades":9,
             "address":{
                "street_no":6,
                "area": "Bangarda",
                "city":"Indore"
             }
           }

std7 = {"id":107,"name":"Divyanshi","sal":9000,"grades":9,
             "address":{
                "street_no":6,
                "area": "Bhawarkua",
                "city":"Indore"
             }
           }

std8 = {"id":108,"name":"Keshav","sal":9000,"grades":9,
             "address":{
                "street_no":6,
                "area": "Purnia",
                "city":"Indore"
             }
           }

std9 = {"id":109,"name":"Anshu","sal":9000,"grades":9,
             "address":{
                "street_no":6,
                "area": "Pipliya",
                "city":"Indore"
             }
           }

std10 = {"id":110,"name":"Sourabh","sal":9000,"grades":9,
             "address":{
                "street_no":6,
                "area": "Mariamta",
                "city":"Indore"
             }
           }

std = [std1, std2, std3, std4, std5, std6, std7, std8, std9, std10]

print(std[0]["address"]["area"])


for i in range(len(std)):
    for key in std[i]:
        if type(std[i][key]) == dict:
            print(key,end=":")
            for new_key in std[i][key]:
                print(std[i][key][new_key],end=" ")
        else:
            print(key, ":",std[i][key],end=" => ")
    print()
