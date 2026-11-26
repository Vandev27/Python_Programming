emp_data = {"id":101,"name":"MAhi","sal":10000.500,
             "address":{
                "street_no":1
                "area": "MR-10"
                "city":"Indore"
             }
           }

#Access Manually
print("Id is", emp_data['id'])
print("Name is",emp_data['name'])
print("Salary is", emp_data['sal'])
print("Address is",emp_data['address']["street_no"],end=" ")
print("Address is",emp_data['address']["area"],end=" ")
print("Address is",emp_data['address']["city"],end=" ")
