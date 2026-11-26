#Dictionary inside the dictionary: It is known as Nested Dictionary
emp_data = {"id":101,"name":"MAhi","sal":10000.500,
             "address":{
                "street_no":1,
                "area": "MR-10",
                "city":"Indore"
             }
           }

#Access by loop
for key in emp_data:
    print(type(key)), " : ",type(emp_data[key])

print()

for key in emp_data:
    if type(emp_data[key]) == dict:
        print(key,end= " ")
        for new_key in emp_data[key]:
            print(emp_data[key][new_key],end=" ")
    else:
        print(key," : ",emp_data[key])

print()