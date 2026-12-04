import csv

with open('student.csv',"w",newline="") as file:
    writer = csv.writer(file)

    #Create Table Header
    writer.writerow(["Id","Name","Age","City","Course"])

    #Insert Student Record
    writer.writerow([101,"Mahi",22,"INdore","Ai"])

    print("Data write successfully!!")